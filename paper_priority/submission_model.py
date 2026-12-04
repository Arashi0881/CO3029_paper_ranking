"""Frozen six-model CO3029 recipe, independent of experiment runners."""
import numpy as np
import pandas as pd
from catboost import CatBoostRegressor
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression, Ridge
from threadpoolctl import threadpool_limits

from .improvement.ensemble import combine
from .improvement.features import title_features
from .selection import apply_policy


def normalized(vectors):
    values = np.asarray(vectors, dtype=np.float64)
    if values.ndim != 2 or not np.isfinite(values).all():
        raise ValueError("Invalid embedding array")
    norms = np.linalg.norm(values, axis=1, keepdims=True)
    if (norms <= 0).any():
        raise ValueError("Embedding array contains a zero vector")
    return values / norms


def train_model(train, title, joint):
    with threadpool_limits(limits=1):
        labels = train.Label
        lexical = title_features("HY", min_df=2)
        metadata = title_features("W", min_df=2, metadata=True)
        logistic = LogisticRegression(C=1, solver="lbfgs", max_iter=3000, tol=1e-6)
        logistic.fit(lexical.fit_transform(train), labels)
        ridge_metadata = Ridge(alpha=1, solver="lsqr", tol=1e-6)
        ridge_metadata.fit(metadata.fit_transform(train), labels)
        ridge_title = Ridge(alpha=.1, solver="lsqr", tol=1e-6).fit(normalized(title), labels)
        ridge_joint = Ridge(alpha=.1, solver="lsqr", tol=1e-6).fit(normalized(joint), labels)
        pca = PCA(n_components=256, svd_solver="full", whiten=False).fit(normalized(title))
        title_pca = pca.transform(normalized(title))[:, :64].astype(np.float32)
        catboost = CatBoostRegressor(
            depth=6, l2_leaf_reg=10, random_strength=5, learning_rate=.02,
            subsample=1.0, rsm=1.0, grow_policy="SymmetricTree", boosting_type="Plain",
            loss_function="RMSE", eval_metric="RMSE", task_type="CPU", thread_count=4,
            bootstrap_type="Bernoulli", sampling_frequency="PerTree", border_count=254,
            leaf_estimation_iterations=1, boost_from_average=True, allow_writing_files=False,
            verbose=False, random_seed=261, iterations=1213, use_best_model=False,
        ).fit(title_pca, labels.to_numpy())
    return {
        "lexical": lexical, "metadata": metadata, "logistic": logistic,
        "ridge_metadata": ridge_metadata, "ridge_title": ridge_title,
        "ridge_joint": ridge_joint, "pca": pca, "catboost": catboost,
        "knn_title": title, "knn_labels": labels.to_numpy(), "knn_ids": train.id.tolist(),
    }


def neighbor_scores(model, title):
    # Sort by ID first so equal cosine distances break ties by ID.
    order = np.argsort(np.asarray(model["knn_ids"], dtype=str), kind="stable")
    reference = normalized(model["knn_title"])[order]
    labels = np.asarray(model["knn_labels"], dtype=float)[order]
    distances = np.maximum(0., 1 - normalized(title) @ reference.T)
    neighbors = np.argsort(distances, axis=1, kind="stable")[:, :30]
    return labels[neighbors].sum(axis=1) / 30


def infer(model, test, title, joint):
    ids = test.id.tolist()

    def scores(values):
        return pd.DataFrame({"id": ids, "rank_score": values})

    def blend(values, baseline, weight):
        return combine(scores(values), baseline, {"mode": "percentile", "weight": weight})

    with threadpool_limits(limits=1):
        logistic = model["logistic"]
        lexical_score = logistic.predict_proba(model["lexical"].transform(test)) @ logistic.classes_.astype(float)
        metadata_score = model["ridge_metadata"].predict(model["metadata"].transform(test))
        title_score = model["ridge_title"].predict(normalized(title))
        title_pca = model["pca"].transform(normalized(title))[:, :64].astype(np.float32)
        cat_score = model["catboost"].predict(title_pca, thread_count=4)
        joint_score = model["ridge_joint"].predict(normalized(joint))

        ranked = blend(lexical_score, scores(metadata_score), .75)
        ranked = blend(title_score, ranked, .50)
        ranked = blend(cat_score, ranked, .25)
        ranked = blend(joint_score, ranked, .20)
        ranked = blend(neighbor_scores(model, title), ranked, .10)
    priority = apply_policy(ids, ranked.rank_score, {"kind": "fraction", "value": .65})
    return pd.DataFrame({"id": ids, "priority": priority})
