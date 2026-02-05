import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("car_price_model.pkl", "rb"))

# Sample input data
# brand, year, km_driven, fuel, transmission, seats
sample_data = pd.DataFrame(
    [[2, 2018, 40000, 1, 0, 5]],
    columns=["brand", "year", "km_driven", "fuel", "transmission", "seats"]
)

# Predict
predicted_price = model.predict(sample_data)

print("Predicted Car Price: ₹", int(predicted_price[0]))