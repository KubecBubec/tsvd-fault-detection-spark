"""
Nazov kroku:
    07_modeling_multiclass_or_multilabel.py

Ucel:
    Natrenovanie aspon 3 klasifikatorov pre detekciu typov poruch podla
    zvolenej formulacie ulohy (multi-class alebo multi-label).

Vstup:
    - outputs/05_train.parquet
    - outputs/05_test.parquet
    - outputs/05_selected_features.json

Vystup:
    - outputs/models/multi/<model_name>
    - outputs/07_multi_predictions.parquet
    - outputs/07_multi_metrics.json

Hlavne stlpce po kroku:
    - prediction/probability pre multi ulohu
    - cielove stlpce podla zvoleneho pristupu

Spustenie:
    python 07_modeling_multiclass_or_multilabel.py

Poznamky:
    - Zvoleny pristup (multi-class vs multi-label) zdovodnite v reporte.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_07_ModelingMulti") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat train/test data.
    # TODO: Pripravit label encoding podla zvoleneho pristupu.
    # TODO: Natrenovat aspon 3 modely pre multi ulohu.
    # TODO: Ulozit modely, predikcie a metriky.

    spark.stop()


if __name__ == "__main__":
    main()
