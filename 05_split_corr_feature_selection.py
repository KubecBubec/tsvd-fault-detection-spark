"""
Nazov kroku:
    05_split_corr_feature_selection.py

Ucel:
    Rozdelenie dat na trenovaciu a testovaciu mnozinu, vypocet korelacii
    v train casti a selekcia atributov podla dolezitosti.

Vstup:
    - outputs/04_daily_features.parquet

Vystup:
    - outputs/05_train.parquet
    - outputs/05_test.parquet
    - outputs/05_correlations.parquet
    - outputs/05_selected_features.json

Hlavne stlpce po kroku:
    - feature vector (alebo zoznam vybranych atributov)
    - cielovy atribut pre binarnu aj multi ulohu

Spustenie:
    python 05_split_corr_feature_selection.py

Poznamky:
    - Vsetky statistiky (korelacie, importance) pocitajte len na train casti.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_05_SplitCorrFeatureSelection") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat outputs/04_daily_features.parquet.
    # TODO: Rozdelit na train/test.
    # TODO: Vypocitat korelacie v train casti.
    # TODO: Vykonat feature selection.
    # TODO: Ulozit train/test + metadata.

    spark.stop()


if __name__ == "__main__":
    main()
