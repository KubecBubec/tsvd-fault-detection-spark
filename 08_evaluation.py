"""
Nazov kroku:
    08_evaluation.py

Ucel:
    Finalne vyhodnotenie modelov na testovacej mnozine a vyber najlepsieho modelu
    podla metrics: precision, recall, F1, MCC + kontingencna tabulka.

Vstup:
    - outputs/06_binary_predictions.parquet
    - outputs/07_multi_predictions.parquet
    - outputs/06_binary_metrics.json (volitelne)
    - outputs/07_multi_metrics.json (volitelne)

Vystup:
    - outputs/08_evaluation_summary.md
    - outputs/08_binary_confusion_matrix.parquet
    - outputs/08_multi_confusion_matrix.parquet
    - outputs/08_best_model.json

Hlavne stlpce po kroku:
    - model_name, precision, recall, f1, mcc

Spustenie:
    python 08_evaluation.py

Poznamky:
    - Pri nevyvazenych triedach uprednostnite F1 a MCC pred samotnou accuracy.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_08_Evaluation") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat predikcie a metriky z modelovacich krokov.
    # TODO: Vypocitat confusion matrix, precision, recall, F1, MCC.
    # TODO: Porovnat modely a vybrat najlepsi model.
    # TODO: Ulozit finalne summary subory.

    spark.stop()


if __name__ == "__main__":
    main()
