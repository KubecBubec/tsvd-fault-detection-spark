"""
Nazov skriptu:
    utils/io_utils.py

Ucel:
    pomocné io funkcie
    Spolocne utility pre nacitanie/ulozenie dat a zakladnu validaciu schemy.

Vstup:
    - Cesty k suborom/parquet datasetom.

Vystup:
    - Spark DataFrame alebo ulozene vystupy na disk.

Spustenie:
    Import v ostatnych skriptoch (nepouziva sa ako samostatny entrypoint).
"""

from pyspark.sql import DataFrame, SparkSession


def read_parquet(spark: SparkSession, path: str) -> DataFrame:
    return spark.read.parquet(path)


def write_parquet(df: DataFrame, path: str, mode: str = "overwrite") -> None:
    df.write.mode(mode).parquet(path)
