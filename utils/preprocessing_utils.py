"""
Nazov skriptu:
    utils/preprocessing_utils.py

Ucel:
    Pomocne funkcie pre predspracovanie: imputacia, osetrenie outlierov,
    priprava statistik.

Vstup:
    - Spark DataFrame + zoznamy atributov.

Vystup:
    - Transformovany Spark DataFrame.

Spustenie:
    Import v krokoch 03 a 04.
"""

from pyspark.sql import DataFrame


def passthrough(df: DataFrame) -> DataFrame:
    """Placeholder utility, nahradte realnou logikou."""
    return df
