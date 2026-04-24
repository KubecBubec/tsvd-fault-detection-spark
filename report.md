# TSVD semestralny projekt - report

## 1. Ciel projektu
- Strucne popiste ciel projektu (detekcia poruch, typ poruch).
- Uvedte, ze riesenie je implementovane v Apache Spark (PySpark).

## 2. Popis vstupnych dat
### 2.1 priebehy.parquet
- Casove priebehy napati a prudov.
- Klucove stlpce: `t_utc`, `eic`, `uX_norm`, `iX_norm`.

### 2.2 Poruchy.xlsx / poruchy.csv
- Evidencia poruch v intervaloch.
- Klucove stlpce: `EIC_kod`, `Datum vzniku poruchy`, `Ukoncenie poruchy`, `Typ poruchy`.

## 3. Integracia dat
- Ako bol realizovany intervalovy join medzi meraniami a poruchami.
- Ako ste riesili sucasny vyskyt viacerych poruch.
- Definicia cielovych atributov:
  - `fault_any` (binarne)
  - multi-label alebo multi-class reprezentacia typov poruch.

## 4. Sampling
- Velkost vzorky (napr. 10 %).
- Sposob stratifikacie.
- Porovnanie distribucii tried pred/po samplingu.

## 5. Predspracovanie a transformacie
### 5.1 Chybajuce hodnoty
- Rozsah missing values.
- Zvolena metoda imputacie.

### 5.2 Outliery
- Metoda detekcie.
- Zvoleny sposob osetrenia.

### 5.3 Popisne statistiky
- Zakladne statistiky atributov.

### 5.4 Denne priebehy
- Agregacie: mean, max, min, skewness, kurtosis.
- Definicia dennych labelov pri poruche pocas dna.

## 6. Rozdelenie dat, korelacie, vyber atributov
- Train/test split (a dovod volby).
- Korelacna analyza v train casti.
- Metoda feature selection a finalny zoznam atributov.

## 7. Modelovanie
### 7.1 Binarna klasifikacia
- Model 1: ...
- Model 2: ...
- Model 3: ...

### 7.2 Klasifikacia typov poruch
- Zvoleny pristup: multi-class alebo multi-label.
- Model 1: ...
- Model 2: ...
- Model 3: ...

## 8. Vyhodnotenie
- Kontingencne tabulky.
- Metriky: precision, recall, F1, MCC.
- Tabulka porovnania modelov.
- Vyber najlepsieho modelu a zdovodnenie.

## 9. Diskusia
- Co fungovalo dobre.
- Limity riesenia (kvalita dat, nevyvazenost tried, aproximacia intervalov poruch).
- Navrhy na zlepsenie.

## 10. Reprodukovatelnost
- Ako spustit pipeline krok za krokom.
- Verzie hlavnych kniznic (PySpark a dalsie).
- Struktura priecinkov projektu.
