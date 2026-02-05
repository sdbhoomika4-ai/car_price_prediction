import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import pickle

# Load dataset
data = pd.read_csv("car_data.csv")

# Convert categorical data to numbers
le = LabelEncoder()
data['brand'] = le.fit_transform(data['brand'])
data['fuel'] = le.fit_transform(data['fuel'])
data['transmission'] = le.fit_transform(data['transmission'])

# Features and target
X = data.drop('price', axis=1)
y = data['price']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("car_price_model.pkl", "wb"))

print("Model trained and saved successfully 🚗✅")