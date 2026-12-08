[English](README.md) | [Slovenčina](README.sk.md)

# Predictive Maintenance System

A Python-based machine monitoring and failure prediction project using Machine Learning.

## Project Overview

This project simulates an industrial machine monitoring system. It uses sensor data to estimate the risk of machine failure based on operating conditions.

The project demonstrates how Python and Machine Learning can be used for basic predictive maintenance.

## Features

- Synthetic industrial sensor data generation
- Data analysis and visualization
- Machine failure classification using Random Forest
- Failure prediction based on sensor values
- Interactive dashboard built with Streamlit
- Prediction history and risk visualization

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Sensor Parameters

The dataset contains the following parameters:

- Temperature
- Vibration
- RPM
- Load
- Runtime

The target variable is `failure`:
- 0 = Normal operation
- 1 = Failure condition

## Machine Learning Model

The project uses a Random Forest Classifier to classify machine operating conditions.

The model is trained and evaluated using a train-test split.

The current model achieved 99.5% accuracy on the synthetic test dataset.

## Dashboard

The Streamlit dashboard allows users to:

- Adjust machine sensor values
- View machine condition predictions
- Monitor estimated failure probability
- Visualize sensor values
- Save and review prediction history

## Dashboard Preview

![Predictive Maintenance Dashboard](images/dashboard.png)

## Project Structure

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

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Predictive_Maintenance_System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

Start the application:

```bash
streamlit run dashboard/app.py
```

## Limitations

This project uses synthetic data generated with predefined rules.

The model learns patterns from these simulated conditions. Its accuracy does not represent real-world industrial failure prediction performance.

The project is intended for educational and portfolio purposes.

## Author

Created as a personal Python and Machine Learning portfolio project.