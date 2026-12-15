"""Historical evaluation report from the supplied CSVs. No inference or retraining."""
import csv
import hashlib
from pathlib import Path

from fastapi import APIRouter

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.router import CurrentPrincipal

router = APIRouter(tags=['model-evaluation'])
RESULTS = Path(__file__).resolve().parents[4] / 'ml/results'
LABELS = ('S', 'I', 'R')


def evaluation_report():
    metrics_file = RESULTS / 'metrics.csv'
    predictions_file = RESULTS / 'held_out_predictions.csv'
    if metrics_file.stat().st_size > 2_000_000 or predictions_file.stat().st_size > 10_000_000:
        raise ValueError('Evaluation report exceeds limits')
    with metrics_file.open(encoding='utf-8-sig', newline='') as stream:
        reports = list(csv.DictReader(stream))
    reported = next(row for row in reports if row['model'] == 'Logistic Regression' and row['study_fold'] == 'Pooled')
    matrix = [[0 for _ in LABELS] for _ in LABELS]
    count = 0
    with predictions_file.open(encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            count += 1
            if count > 100_000:
                raise ValueError('Evaluation row limit exceeded')
            matrix[LABELS.index(row['target'])][LABELS.index(row['Logistic Regression'])] += 1
    if not count or count != int(reported['n']):
        raise ValueError('Evaluation counts differ')
    per_class = []
    for i, label in enumerate(LABELS):
        tp = matrix[i][i]
        support = sum(matrix[i])
        predicted = sum(row[i] for row in matrix)
        precision = tp / predicted if predicted else 0.0
        recall = tp / support if support else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class.append(dict(label=label, precision=precision, recall=recall, f1=f1, support=support))
    accuracy = sum(matrix[i][i] for i in range(3)) / count
    if abs(accuracy - float(reported['accuracy'])) > 1e-9:
        raise ValueError('Evaluation accuracy differs')
    return {
        'model': 'Logistic Regression', 'model_version': '1.0.0', 'sample_count': count,
        'evaluation_status': 'reported_exploratory', 'evaluation_date': None,
        'dataset': 'Supplied held-out study folds', 'classes': list(LABELS),
        'accuracy': accuracy, 'precision_macro': sum(r['precision'] for r in per_class) / 3,
        'recall_macro': sum(r['recall'] for r in per_class) / 3,
        'f1_macro': sum(r['f1'] for r in per_class) / 3,
        'confusion_matrix': matrix, 'per_class': per_class,
        'source_files': ['ml/results/metrics.csv', 'ml/results/held_out_predictions.csv'],
        'report_sha256': hashlib.sha256(predictions_file.read_bytes()).hexdigest(),
        'limitations': ['Historical exploratory evaluation, not clinical validation.',
                        'Class I recall is low. Review the class-level results.',
                        'These are evaluation records, not results from the current user session.'],
    }


@router.get('/lab/model-evaluation')
def report(_principal: CurrentPrincipal):
    try:
        return evaluation_report()
    except (OSError, ValueError, KeyError, StopIteration):
        raise ApiProblem(503, ErrorCode.MODEL_UNAVAILABLE, 'Evaluation report unavailable') from None
