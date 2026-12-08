import joblib
import pandas as pd

# Load the saved model
model = joblib.load("models/failure_prediction_model.pkl")

# Create sensor data for a new machine
new_machine = pd.DataFrame({
    "temperature": [101],
    "vibration": [7.5],
    "rpm": [1500],
    "load": [80],
    "runtime": [3000]
})

# Predict machine failure
prediction = model.predict(new_machine)

# Get failure probability
probability = model.predict_proba(new_machine)[0][1]

# Display the result
print("Machine prediction:")

if prediction[0] == 1:
    print("WARNING: Machine failure predicted!")
else:
    print("Machine condition: NORMAL")

print(f"Failure probability: {probability * 100:.2f}%")