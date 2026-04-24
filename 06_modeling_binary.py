"""
Nazov kroku:
    06_modeling_binary.py

Ucel:
    Natrenovanie aspon 3 binarnych klasifikatorov pre detekciu poruchy
    lubovolneho typu.

Vstup:
    - outputs/05_train.parquet
    - outputs/05_test.parquet (volitelne na priebezne porovnanie)
    - outputs/05_selected_features.json

Vystup:
    - outputs/models/binary/<model_name>
    - outputs/06_binary_predictions.parquet
    - outputs/06_binary_metrics.json

Hlavne stlpce po kroku:
    - prediction, probability, label (fault_any)

Spustenie:
    python 06_modeling_binary.py

Poznamky:
    - Odporucane modely: LogisticRegression, RandomForestClassifier, GBTClassifier.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_06_ModelingBinary") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat train/test data.
    # TODO: Pripravit pipeline (VectorAssembler + classifier).
    # TODO: Natrenovat aspon 3 binarne modely.
    # TODO: Ulozit modely, predikcie a zakladne metriky.

    spark.stop()


if __name__ == "__main__":
    main()
