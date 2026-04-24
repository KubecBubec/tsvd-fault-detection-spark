"""
Nazov kroku:
    03_preprocessing.py

Ucel:
    Predspracovanie dat: identifikacia a nahradenie chybajucich hodnot,
    osetrenie outlierov a vypocet zakladnych popisnych statistik.

Vstup:
    - outputs/02_sampled.parquet (alebo outputs/01_integrated.parquet, podla dohody timu)

Vystup:
    - outputs/03_preprocessed.parquet
    - outputs/03_descriptive_stats.parquet

Hlavne stlpce po kroku:
    - ciste numericke atributy pripravenene na agregacie/modelovanie
    - cielove atributy zachovane bez nejasnych transformacii

Spustenie:
    python 03_preprocessing.py

Poznamky:
    - Outliery osetrite konzistentne (clip/winsorize/remove) a zapisujte rozhodnutia do reportu.
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_03_Preprocessing") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat vstupny dataset.
    # TODO: Vyhodnotit missing values a aplikovat imputaciu.
    # TODO: Detegovat a osetrit outliery.
    # TODO: Vypocitat a ulozit popisne statistiky.
    # TODO: Ulozit outputs/03_preprocessed.parquet.

    spark.stop()


if __name__ == "__main__":
    main()
