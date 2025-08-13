import pandas as pd
import pickle as pk
import streamlit as st

# Load the trained model
with open(r"C:\Users\saive\OneDrive\Desktop\House price prediction\House_Prediction_model.pkl", "rb") as f:
    model = pk.load(f)

# Load the cleaned dataset
data = pd.read_csv(r"C:\Users\saive\OneDrive\Desktop\House price prediction\Cleaned_data.csv")

st.header('Bangalore House Price Predictor')

# User inputs
loc = st.selectbox('Choose the location', data['location'].unique())
sqft = st.number_input('Enter Total sqft')
beds = st.number_input('Enter number of Bedrooms')
bath = st.number_input('Enter number of Bathrooms')
balc = st.number_input('Enter number of Balconies')

# Prepare the input
input_data = pd.DataFrame([[loc, sqft, bath, balc, beds]],
                          columns=['location', 'total_sqft', 'bath', 'balcony', 'bedrooms'])

# Prediction
if st.button('Predict Price'):
    output = model.predict(input_data)
    st.success(f"Price of the House is ₹ {output[0] * 100000:,.2f}")
    


