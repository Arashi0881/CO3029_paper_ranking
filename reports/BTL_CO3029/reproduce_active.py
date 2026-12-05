"""Train the submitted model or infer a checksum-verified CSV."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from paper_priority.submission_model import infer, train_model

CSV_SHA256 = "8bfc5a03752f50b4982f2fb165aeeae8df694e83a2bb03d4bb8b56c2ae90824b"


def load_inputs(folder, split, count):
    manifest = json.loads((HERE / "input-manifest.json").read_text(encoding="utf-8"))

    def checked(name):
        path = folder / name
        with path.open("rb") as stream:
            checksum = hashlib.file_digest(stream, "sha256").hexdigest()
        if checksum != manifest[name]["sha256"]:
            raise ValueError(f"Input checksum mismatch: {path}")
        return path

    frame = pd.read_csv(checked(split + ".csv"), dtype={"id": str}, keep_default_na=False)
    rows = json.loads(checked("embedding-rows.json").read_text(encoding="utf-8"))
    positions = {row["id"]: i for i, row in enumerate(rows) if row["split"] == split}
    if len(frame) != count or not frame.id.is_unique or set(frame.id) != set(positions):
        raise ValueError(f"Unexpected {split} IDs")
    indices = [positions[i] for i in frame.id]
    title = np.load(checked("embeddings-title.npy"), allow_pickle=False)
    joint = np.load(checked("embeddings-title_abstract.npy"), allow_pickle=False)
    if title.shape != joint.shape or title.shape != (len(rows), 768):
        raise ValueError("Embedding dimensions differ from the manifest")
    return frame, title[indices], joint[indices]


def compare_priority(prediction):
    expected = pd.read_csv(HERE / "submission-active.csv", dtype={"id": str}, float_precision="round_trip")
    actual = prediction.set_index("id").loc[expected.id, "priority"].to_numpy()
    reference = expected.priority.to_numpy()
    def order(scores):
        return sorted((i for i, value in enumerate(scores) if value > 0),
                      key=lambda i: (-scores[i], expected.id.iat[i]))
    return {
        "selection_changes": int(np.count_nonzero((actual > 0) != (reference > 0))),
        "priority_changes": int(np.count_nonzero(actual != reference)),
        "same_reading_order": order(actual) == order(reference),
        "max_abs_priority_delta": float(np.max(np.abs(actual - reference))),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=ROOT / "active-inputs")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--train-model", type=Path, help="Save a newly trained model to this path")
    mode.add_argument("--model", type=Path, help="Infer from the model written by --train-model")
    parser.add_argument("--out", type=Path, help="Write predictions to this path")
    parser.add_argument("--allow-platform-drift", action="store_true",
                        help="Write an unverified CSV if predictions differ from the released CSV")
    args = parser.parse_args()
    if bool(args.model) != bool(args.out):
        parser.error("--out is required with --model and only applies to inference")
    if args.allow_platform_drift and not args.model:
        parser.error("--allow-platform-drift requires --model")
    output = args.train_model or args.out
    if output.exists():
        raise FileExistsError(f"Choose a new output path: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)

    if args.train_model:
        data = load_inputs(args.inputs, "train", 2494)
        model = train_model(*data)
        with output.open("xb") as stream:
            joblib.dump(model, stream)
        print(f"Trained on 2494 rows: {output}")
        return

    data = load_inputs(args.inputs, "test", 596)
    prediction = infer(joblib.load(args.model), *data)
    csv = prediction.to_csv(index=False, float_format="%.17g", lineterminator="\r\n").encode("utf-8")
    checksum = hashlib.sha256(csv).hexdigest()
    if checksum != CSV_SHA256:
        diagnostics = json.dumps(compare_priority(prediction))
        if not args.allow_platform_drift:
            raise ValueError(f"Generated CSV differs from the release: {checksum}. {diagnostics}")
        print(f"Platform-specific CSV (SHA-256 {checksum}): {diagnostics}")
    with output.open("xb") as stream:
        stream.write(csv)
    status = "Byte-identical" if checksum == CSV_SHA256 else "Unverified against release hash"
    print(f"{status}: {output} (SHA-256 {checksum})")


if __name__ == "__main__":
    main()
