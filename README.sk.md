[English](README.md) | [Slovenčina](README.sk.md)

# Systém prediktívnej údržby

Projekt monitorovania priemyselného stroja a predikcie porúch vytvorený pomocou Pythonu a Machine Learning.

## Prehľad projektu

Tento projekt simuluje systém monitorovania priemyselného stroja. Využíva údaje zo senzorov na odhad rizika poruchy stroja na základe jeho prevádzkových podmienok.

Projekt demonštruje, ako možno využiť Python a Machine Learning na základnú prediktívnu údržbu.

## Funkcionality

- Generovanie syntetických priemyselných dát zo senzorov
- Analýza a vizualizácia dát
- Klasifikácia porúch strojov pomocou algoritmu Random Forest
- Predikcia poruchy na základe hodnôt zo senzorov
- Interaktívny dashboard vytvorený pomocou Streamlit
- História predikcií a vizualizácia rizika poruchy

## Použité technológie

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Parametre senzorov

Dataset obsahuje nasledujúce parametre:

- Teplota
- Vibrácie
- Otáčky (RPM)
- Zaťaženie
- Prevádzkový čas

Cieľová premenná je `failure`:
- 0 = Normálna prevádzka
- 1 = Stav poruchy

## Model strojového učenia

Projekt využíva klasifikátor Random Forest na klasifikáciu prevádzkového stavu stroja.

Model je trénovaný a vyhodnocovaný pomocou rozdelenia dát na tréningovú a testovaciu množinu.

Aktuálny model dosiahol presnosť 99,5 % na syntetickej testovacej množine dát.

## Dashboard

Dashboard vytvorený pomocou Streamlit umožňuje používateľom:

- Upravovať hodnoty zo senzorov stroja
- Zobrazovať predikcie prevádzkového stavu stroja
- Sledovať odhadovanú pravdepodobnosť poruchy
- Vizualizovať hodnoty zo senzorov
- Ukladať a prezerať históriu predikcií

## Štruktúra projektu

```text
Predictive_Maintenance_System/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── machine_sensor_data.csv
│
├── models/
│   └── failure_prediction_model.pkl
│
├── src/
│   ├── analyze_data.py
│   ├── generate_data.py
│   ├── generate_dataset.py
│   ├── predict_failure.py
│   └── train_model.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Inštalácia

Naklonovanie repozitára:

```bash
git clone YOUR_REPOSITORY_URL
```

Prechod do priečinka projektu:

```bash
cd Predictive_Maintenance_System
```

Inštalácia potrebných knižníc:

```bash
pip install -r requirements.txt
```

## Spustenie dashboardu

Spustenie aplikácie:

```bash
streamlit run dashboard/app.py
```

## Obmedzenia projektu

Projekt využíva syntetické dáta generované pomocou vopred definovaných pravidiel.

Model sa učí vzory z týchto simulovaných podmienok. Jeho dosiahnutá presnosť nepredstavuje skutočnú výkonnosť pri predikcii porúch v priemyselnom prostredí.

Projekt je určený na vzdelávacie účely a prezentáciu praktických zručností v portfóliu.

## Autor

Vytvorené ako osobný portfóliový projekt zameraný na Python a Machine Learning.