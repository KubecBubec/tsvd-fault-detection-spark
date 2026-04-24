"""
Nazov skriptu:
    utils/eval_utils.py

Ucel:
    pomocné eval funkcie
    Spolocne utility pre vyhodnotenie klasifikacie (precision, recall, F1, MCC)
    a pripravu summary vystupov.

Vstup:
    - Predikcie modelu (DataFrame so stlpcami label/prediction).

Vystup:
    - Metriky vo forme slovnika alebo DataFrame.

Spustenie:
    Import v kroku 08_evaluation.py.
"""

from typing import Dict


def empty_metrics() -> Dict[str, float]:
    """Placeholder pre inicializaciu metrik."""
    return {"precision": 0.0, "recall": 0.0, "f1": 0.0, "mcc": 0.0}
