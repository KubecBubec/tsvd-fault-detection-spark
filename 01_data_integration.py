"""
Nazov kroku:
    01_data_integration.py

Ucel:
    Nacitanie a integracia merani (priebehy) s udajmi o poruchach.
    Vytvorenie cieloveho atributu pre dalsie kroky pipeline.

Vstup:
    - data/priebehy.parquet
    - data/poruchy.csv (odporucana konverzia z Poruchy.xlsx)

Vystup:
    - outputs/01_integrated.parquet
    - volitelne: outputs/01_data_quality.json

Hlavne stlpce po kroku:
    - t_utc, eic
    - merane atributy (napr. u1_norm, u2_norm, u3_norm, i1_norm, i2_norm, i3_norm)
    - fault_any (binarny target)
    - fault_type_* alebo fault_type (podla multi-label/multi-class pristupu)

Spustenie:
    python 01_data_integration.py

Poznamky:
    - Pri intervalovom join-e pouzite podmienku: fault_start <= t_utc <= fault_end.
    - Pri sucasnych poruchach zvolte konzistentne pravidlo (multi-label/multi-class).
"""

from pyspark.sql import SparkSession


def build_spark(app_name: str = "TSVD_01_DataIntegration") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .getOrCreate()
    )


def main() -> None:
    spark = build_spark()

    # TODO: Nacitat priebehy.parquet.
    # TODO: Nacitat poruchy.csv a zjednotit nazvy stlpcov.
    # TODO: Pretypovat datumy/casy na korektny typ.
    # TODO: Spravit join podla eic a casoveho intervalu.
    # TODO: Vytvorit cielove atributy a ulozit outputs/01_integrated.parquet.

    spark.stop()


if __name__ == "__main__":
    main()
