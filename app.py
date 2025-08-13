import pandas as pandas
import pickle as pickle
import streamlit as streamlit as st

model = pk.load(open('House_Prediction_model.pkl', 'rb'))


st.header('Banglore House  prices predictor')
model = pk.load(open(r"C:\Users\saive\OneDrive\Desktop\House price prediction\House_Prediction_model.pkl", "rb"))



loc = st.selectbox('choose the location',data['location'].unique())
sqft = st.number_input('Enter Total sqft')
beds = st.number_input('Enter no of Bedrooms')
bath = st.number_input('Enter no of Bathrooms')
balc = st.number_input('Enter no of Balconies')

input = pd.DataFrame([[loc,sqft,bath,balc,beds]],columns=['location','total_sqft','bath','balcony','bedrooms'])dump

if st.button('predict price'):
   output =  model.predict(input)
   out_str = 'price of the House is '+ str(output[0]*100000)
