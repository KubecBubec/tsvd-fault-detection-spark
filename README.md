# TSVD Fault Detection Spark

Semestralny projekt pre predmet TSVD zamerany na spracovanie merani napati/prudov
a detekciu poruch v prostredi Apache Spark (PySpark).

## Co projekt robi
- Integruje merania (`priebehy.parquet`) s intervalovymi zaznamami poruch.
- Pripravuje data pre modelovanie (sampling, preprocessing, denne agregacie).
- Trenuje modely pre:
  - binarnu detekciu poruchy (`fault_any`),
  - klasifikaciu typov poruch (multi-class alebo multi-label).
- Vyhodnocuje modely metrikami: precision, recall, F1, MCC a kontingencnou tabulkou.

## Struktura projektu
- `01_data_integration.py` - nacitanie a integracia datasetov
- `02_sampling.py` - stratifikovany sampling
- `03_preprocessing.py` - missing values, outliery, popisne statistiky
- `04_daily_features.py` - denne agregacie atributov
- `05_split_corr_feature_selection.py` - train/test split, korelacie, vyber atributov
- `06_modeling_binary.py` - modely pre binarnu ulohu
- `07_modeling_multiclass_or_multilabel.py` - modely pre typy poruch
- `08_evaluation.py` - finalne vyhodnotenie modelov
- `utils/` - spolocne pomocne funkcie (I/O, preprocessing, evaluacia)
- `data/` - vstupne data
- `outputs/` - medzivystupy, modely, metriky
- `report.md` - sablona dokumentacie projektu

## Vstupne data
- `data/priebehy.parquet`
  - stlpce typu: `t_utc`, `eic`, `uX_norm`, `iX_norm`
- `data/poruchy.csv` (odporucana konverzia z `Poruchy.xlsx`)
  - stlpce typu: `EIC_kod`, `Datum vzniku poruchy`, `Ukoncenie poruchy`, `Typ poruchy`

## Poznamka k zavislostiam
Projekt vyzaduje nainstalovany `pyspark` v aktivnom Python prostredi.
Ak IDE hlasi chybu `Import "pyspark.sql" could not be resolved`, zvycajne ide o
chybajucu kniznicu alebo zly vybrany interpreter.

## Zakladne spustenie
Spustajte jednotlive kroky postupne:

```bash
python 01_data_integration.py
python 02_sampling.py
python 03_preprocessing.py
python 04_daily_features.py
python 05_split_corr_feature_selection.py
python 06_modeling_binary.py
python 07_modeling_multiclass_or_multilabel.py
python 08_evaluation.py
```

## Timova poznamka
Kazdy skript obsahuje na zaciatku jednotny blok s popisom:
ucel, vstup, vystup a sposob spustenia. To sluzi na jednoduchsie timove odovzdanie
a obhajobu projektu.
