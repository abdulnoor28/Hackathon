import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# Step 1: Generate synthetic attendance data
np.random.seed(42)  # For reproducibility
num_samples = 1000

# Attendance percentage (0-100)
attendance = np.random.uniform(0, 100, num_samples)

# Pass/Fail label: Pass if attendance > 75, else Fail
pass_fail = (attendance > 75).astype(int)  # 1 for Pass, 0 for Fail

# Create DataFrame
data = pd.DataFrame({
    'attendance': attendance,
    'pass_fail': pass_fail
})

print("Sample of the generated dataset:")
print(data.head())

# Step 2: Split the data into training and testing sets
X = data[['attendance']]
y = data['pass_fail']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 3: Build and train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 4: Make predictions and evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy:.2f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Step 5: Visualize the results (optional)
plt.scatter(X_test, y_test, color='blue', label='Actual')
plt.scatter(X_test, y_pred, color='red', marker='x', label='Predicted')
plt.xlabel('Attendance (%)')
plt.ylabel('Pass (1) / Fail (0)')
plt.title('Attendance vs Pass/Fail Prediction')
plt.legend()
plt.show()

# Step 6: Example prediction
example_attendance = 80
prediction = model.predict([[example_attendance]])
print(f"\nPrediction for {example_attendance}% attendance: {'Pass' if prediction[0] == 1 else 'Fail'}")
