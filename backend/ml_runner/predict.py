"""Isolated ceftazidime S/I/R runner.

Contract: `python -I -B predict.py` reads one JSON object from stdin
({"features": {"ast__<drug>": "S"|"I"|"R"|null, ...}}) and writes one JSON object
to stdout. `--describe` prints model metadata and takes no input.
The pickle is loaded only after its SHA-256 matches models/MODEL.json.
"""
import hashlib
import json
import os
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
MAX_INPUT = 16 * 1024
CLASSES = ("S", "I", "R")
RESULTS = HERE.parents[1] / "ml" / "results"


def fail(code):
    sys.stderr.write(code)
    sys.exit(2)


def artifact_path(meta):
    override = os.environ.get("ML_MODEL_PATH")
    if override:
        return Path(override)
    local_copy = HERE / "models" / meta["file"]
    return local_copy if local_copy.is_file() else RESULTS / meta["file"]


def load():
    meta = json.loads((HERE / "models" / "MODEL.json").read_text(encoding="utf-8"))
    blob = artifact_path(meta).read_bytes()
    if hashlib.sha256(blob).hexdigest() != meta["sha256"]:
        fail("model_digest_mismatch")
    import joblib
    import io
    bundle = joblib.load(io.BytesIO(blob))
    return meta, bundle


def describe(meta, bundle):
    return {
        "model_key": meta["model_key"], "version": meta["version"],
        "target_antibiotic": meta["target_antibiotic"],
        "feature_columns": list(bundle["feature_columns"]),
        "sha256": meta["sha256"], "evaluation": meta["evaluation"],
    }


def infer(meta, bundle, raw):
    if len(raw) > MAX_INPUT:
        fail("input_too_large")
    try:
        features = json.loads(raw)["features"]
    except (ValueError, KeyError, TypeError):
        fail("bad_input")
    columns = list(bundle["feature_columns"])
    if not isinstance(features, dict) or not set(features) <= set(columns):
        fail("bad_features")
    if any(v not in (*CLASSES, None) for v in features.values()):
        fail("bad_values")
    if all(v is None for v in features.values()):
        fail("no_features")
    import numpy as np
    model = bundle["models"][meta["estimator"]]
    # The pipeline was fitted on a DataFrame. An unnamed row is read by position, so the
    # fitted column order must match exactly. This avoids requiring pandas in the runtime.
    if list(getattr(model[0], "feature_names_in_", columns)) != columns:
        fail("feature_order_mismatch")
    row = np.array([[features.get(c) or bundle["missing_value"] for c in columns]], dtype=object)
    proba = model.predict_proba(row)[0]
    labels = list(model.classes_ if hasattr(model, "classes_") else model[-1].classes_)
    scores = {label: 0.0 for label in CLASSES}
    for label, probability in zip(labels, proba):
        scores[str(label)] = float(probability)
    total = sum(scores.values()) or 1.0
    scores = {key: round(min(1.0, max(0.0, value / total)), 6) for key, value in scores.items()}
    predicted = max(CLASSES, key=lambda key: scores[key])
    return {"model_key": meta["model_key"], "version": meta["version"],
            "predicted_class": predicted, "scores": scores}


def main():
    meta, bundle = load()
    if "--describe" in sys.argv:
        json.dump(describe(meta, bundle), sys.stdout)
        return
    if "--worker" in sys.argv:
        # Import before announcing readiness. The inference deadline excludes cold imports.
        import numpy
        import sklearn  # noqa: F401
        print(json.dumps(describe(meta, bundle)), flush=True)
        while True:
            raw = sys.stdin.buffer.readline(MAX_INPUT + 2)
            if not raw:
                return
            if len(raw) > MAX_INPUT or not raw.endswith(b"\n"):
                fail("input_too_large")
            current = json.loads((HERE / "models" / "MODEL.json").read_text(encoding="utf-8"))
            if current != meta or hashlib.sha256(artifact_path(meta).read_bytes()).hexdigest() != meta["sha256"]:
                fail("model_changed")
            print(json.dumps(infer(meta, bundle, raw)), flush=True)
    else:
        json.dump(infer(meta, bundle, sys.stdin.read(MAX_INPUT + 1)), sys.stdout)


if __name__ == "__main__":
    main()
