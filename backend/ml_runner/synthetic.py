"""Fixed synthetic scenarios for the user-supplied phenotypic model."""
import hashlib
import json
import sys
from pathlib import Path

HASH = '8f82e3f98cf7dda8047b4da0838ece5c05733258b51b7843f7d9c33276c817c3'
artifact = Path(__file__).resolve().parents[2] / 'ml/results/other_ast_models.joblib'
if hashlib.sha256(artifact.read_bytes()).hexdigest() != HASH:
    raise RuntimeError('Artifact hash mismatch')
request = json.loads(sys.stdin.buffer.read(1024))
scenario = request['scenario']
if scenario not in ('all_S', 'all_R', 'mixed'):
    raise ValueError('Unknown synthetic scenario')

import joblib
import sklearn

if sklearn.__version__ != '1.9.0':
    raise RuntimeError('Incompatible dependency version')
bundle = joblib.load(artifact)
columns = bundle['feature_columns']
if len(columns) != 31 or len(set(columns)) != 31:
    raise RuntimeError('Incompatible feature contract')
model = bundle['models']['Logistic Regression']
features = {column: ('S' if scenario == 'all_S' else 'R' if scenario == 'all_R' else ('S', 'I', 'R')[i % 3]) for i, column in enumerate(columns)}
frame = [[features[column] for column in columns]]
prediction = str(model.predict(frame)[0])
scores = {str(label): float(value) for label, value in zip(model.classes_, model.predict_proba(frame)[0])}
print(json.dumps({'scenario': scenario, 'model': 'Logistic Regression', 'feature_count': 31,
                 'predicted_class': prediction, 'scores': scores, 'input': features,
                 'synthetic_only': True, 'artifact_sha256': HASH}, allow_nan=False))
