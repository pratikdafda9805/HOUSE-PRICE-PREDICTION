import pickle as pkl
from unittest import result
import math
import numpy as np
import pandas as pd
import streamlit as st

df = pd.read_csv('houseofbang.csv')
model = pkl.load(open('model_bang.pkl','rb'))

st.title('Bangulure House Price Prediction')
areatype=st.selectbox("Enter the type of area in bangelure",df['area_type'].sort_values().unique())
location=st.selectbox("Enter your diseired location in bangelure",df['location'].sort_values().unique())
numberofrooms=st.text_input("Enter the number of rooms")
sqftarea=st.text_input("Enter area of house in sqft")
numberofbathrooms=st.text_input("Enter the numbers of bathrooms")

if st.button("Predict"):
   result =  model.predict(pd.DataFrame([[areatype,location,int(numberofrooms),int(sqftarea),int(numberofbathrooms)]],columns=['area_type', 'location', 'size', 'total_sqft', 'bath']))
   st.header('the price of the house is ')
   st.subheader(f"₹ {round(result[0], 2):,.2f}")