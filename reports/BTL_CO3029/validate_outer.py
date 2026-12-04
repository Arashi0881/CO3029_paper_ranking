"""Rescore the archived five development batches independently."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from paper_priority.metric import evaluate

def main(folder):
    truth = json.loads((folder / "truth-development.json").read_text(encoding="utf-8"))
    seen = set()
    metrics = []
    for i in range(5):
        frame = pd.read_csv(folder / f"outer-{i}.csv", dtype={"id": str}, float_precision="round_trip")
        if seen.intersection(frame.id):
            raise ValueError("Repeated outer evaluation ID")
        seen.update(frame.id)
        result = evaluate(frame.id, [truth[k] for k in frame.id], frame.priority)
        row = [result[key] for key in ("Q", "R", "Score")]
        print(f"outer-{i}", *row)
        metrics.append(row)
    mean = np.mean(metrics, axis=0)
    if seen != set(truth) or len(seen) != 2181 or not np.allclose(
        mean, [0.540609754029, 0.817410587659, 0.650781709291], rtol=0, atol=1e-12
    ):
        raise ValueError("Outer replay differs from report")
    print("mean Q, R, Score:", *mean)

if __name__ == "__main__":
    main(Path(sys.argv[1]))
