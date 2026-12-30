import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# read data
df = pd.read_csv('dataset/emp_loc_salary.csv')

# separate input and output
x = df[['experience', 'location']]
y = df['salary']

# one-hot encoding for location
x = pd.get_dummies(x, columns=['location'], dtype=int)

# create and train the model
model = LinearRegression()
model.fit(x, y)

# save the model along with its column order
joblib.dump({'model': model, 'columns': list(x.columns)}, 'salary_location_model.pkl')
print("Model saved")

# inference
new_emp = pd.DataFrame({'experience': [2], 'location': ['Bangalore']})
new_emp = pd.get_dummies(new_emp, columns=['location'], dtype=int)
new_emp = new_emp.reindex(columns=x.columns, fill_value=0)

response = model.predict(new_emp)
print("Predicted output:", response)