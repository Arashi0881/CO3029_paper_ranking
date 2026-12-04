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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=ROOT / "active-inputs")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--train-model", type=Path, help="Save a newly trained model to this path")
    mode.add_argument("--model", type=Path, help="Infer from the model written by --train-model")
    parser.add_argument("--out", type=Path, help="Write verified predictions to this path")
    args = parser.parse_args()
    if bool(args.model) != bool(args.out):
        parser.error("--out is required with --model and only applies to inference")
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
        raise ValueError(f"Generated CSV differs from the release: {checksum}")
    with output.open("xb") as stream:
        stream.write(csv)
    print(f"Verified 596 rows, 388 positive, 208 zero: {output} (SHA-256 {checksum})")


if __name__ == "__main__":
    main()
