import joblib
import pandas as pd

# Load saved model
model = joblib.load("student_model.pkl")

# Take input from user
study_hours = float(input("Enter Study Hours: "))
attendance = float(input("Enter Attendance Percentage: "))
previous_score = float(input("Enter Previous Score: "))

# Create dataframe
new_data = pd.DataFrame({
    "StudyHours": [study_hours],
    "Attendance": [attendance],
    "PreviousScore": [previous_score]
})

# Predict
prediction = model.predict(new_data)

if prediction[0] == 1:
    print("\nPrediction: PASS")
else:
    print("\nPrediction: FAIL")