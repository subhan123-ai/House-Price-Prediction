import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,r2_score
import pickle
df=pd.read_csv("dataset/house_data.csv")
print("Original Dataset:")
print(df)
print("Dataset Information:")
print(df.info())
print("Statistical Summary:")
print(df.describe())
print("Misssing Values:")
print(df.isnull().sum())
print("Duplicates Rows:")
print(df.duplicated().sum())
df=df.drop_duplicates()
x=df[["Area","Bedrooms","Bathrooms","Age"]]
y=df["Price"]
x_train,x_test,y_train,y_test=train_test_split(
    x,y,
    test_size=0.2,
    random_state=42
    )
model=LinearRegression()
model.fit(x_train,y_train)
predictions=model.predict(x_test)
print("Actual Prices:")
print(y_test.values)
print("Predicted Prices:")
print(predictions)
mae=mean_absolute_error(y_test,predictions)
r2=r2_score(y_test,predictions)
print("Mean Absolute Error:",mae)
print("R2 score:",r2)
with open("house_model.pk1","wb")as file:
    pickle.dump(model,file)
print("Model Saved Successfully!")
