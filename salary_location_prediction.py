import pandas as pd
from sklearn.linear_model import LinearRegression

#read data
df=pd.read_csv('dataset\emp_loc_salary.csv')


#sepearate the input and output
x=df[['experience','location']]
y=df['salary']

#convert location into numerical value >> one-hot encoding
x=pd.get_dummies(x,columns=['location'],dtype=int)
#based on the one hot coding we are getting 4 input now exp,l_bang,l_pune,l_hyderabad
# print(x.to_string())
# print(y)

#create model
model=LinearRegression()
#train model
model.fit(x,y)

#inference
new_emp=pd.DataFrame({
    'experience': [2],
    'location': ['Bangalore']
})

#as model is trained on 4 parameters we have to provide same 4 values for inference
new_emp=pd.get_dummies(new_emp,columns=['location'],dtype=int)
new_emp=new_emp.reindex(columns=x.columns,fill_value=0)

response=model.predict(new_emp)
print(response)

