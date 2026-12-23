from sklearn.linear_model import LinearRegression
import pandas as pd

#read data from csv
df=pd.read_csv('dataset\emp_salary.csv')

#separate input and output data
 
x=df[['experience']]   #input is required in the form of df so double brackets
y=df['salary']         #output can be series so fine

#create a model object
model=LinearRegression()


#train the model
model.fit(x,y)

#inference >> predict output for new data
new_emp_experience=pd.DataFrame({
    'experience':[6,1.5,1.3,15]
})

response=model.predict(new_emp_experience)
print("Predicted output :", response)


