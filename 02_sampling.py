"""
Nazov kroku:
    02_sampling.py

Ucel:
    Vytvorenie stratifikovanej vzorky datasetu (napr. 10 %) so zachovanim
    rozlozenia cieloveho atributu.

Vstup:
    - outputs/01_integrated.parquet

Vystup:
    - outputs/02_sampled.parquet
    - volitelne: outputs/02_sampling_report.json

Hlavne stlpce po kroku:
    - rovnake ako vstup (bez straty dolezitych atributov)

Spustenie:
    python 02_sampling.py

Poznamky:
    - Stratifikaciu odporucame robit minimalne podla fault_any.
    - Pri multi-label variante zvazte vhodnu aproximaciu stratifikacie.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_02_Sampling") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat outputs/01_integrated.parquet.
    # TODO: Vypocitat podiely tried.
    # TODO: Vykonat stratifikovany sampling (napr. 10 %).
    # TODO: Ulozit outputs/02_sampled.parquet.

    spark.stop()


if __name__ == "__main__":
    main()
