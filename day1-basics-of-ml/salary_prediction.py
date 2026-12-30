from sklearn.linear_model import LinearRegression
import pandas as pd
import joblib

# read data from csv
df = pd.read_csv('dataset/emp_salary.csv')

# separate input and output data
x = df[['experience']]   # input must be 2D, so double brackets
y = df['salary']         # output can be a Series

# create and train the model
model = LinearRegression()
model.fit(x, y)

# save the model
joblib.dump(model, 'salary_model.pkl')
print("Model saved")

# inference
new_emp_experience = pd.DataFrame({'experience': [6, 1.5, 1.3, 15]})
response = model.predict(new_emp_experience)
print("Predicted output:", response)