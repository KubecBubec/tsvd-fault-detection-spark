"""
Nazov kroku:
    04_daily_features.py

Ucel:
    Transformacia povodnych merani na denne priebehy (eic + den) a vypocet
    agregovanych statistik pre kazdu meranu velicinu.

Vstup:
    - outputs/03_preprocessed.parquet

Vystup:
    - outputs/04_daily_features.parquet

Hlavne stlpce po kroku:
    - eic, day
    - pre kazdu velicinu: mean, max, min, skewness, kurtosis
    - cielovy atribut na dennej urovni

Spustenie:
    python 04_daily_features.py

Poznamky:
    - Jasne definujte pravidlo pre dni, v ktorych porucha vznikla alebo skoncila.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_04_DailyFeatures") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat outputs/03_preprocessed.parquet.
    # TODO: Vytvorit atribut day z t_utc.
    # TODO: Agregovat atributy na dennej urovni.
    # TODO: Vytvorit denny target.
    # TODO: Ulozit outputs/04_daily_features.parquet.

    spark.stop()


if __name__ == "__main__":
    main()
