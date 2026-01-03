import streamlit as st
import pickle
import numpy as np
from PIL import Image

# create a function
def main():

    # title
    st.title(':green[🌸 IRIS FLOWER PREDICTION]')

    # read image (keep image in same folder for deployment)
    image = Image.open(r"C:\Users\hp\OneDrive\log\photo-1606041008023-472dfb5e530f.jpeg")
    st.image(image, width=600)

    st.subheader("Enter Flower Measurements")

    # input features
    
    sepal_length = st.text_input('Sepal Length (cm)', 'Type here')
    sepal_width  = st.text_input('Sepal Width (cm)', 'Type here')
    petal_length = st.text_input('Petal Length (cm)', 'Type here')
    petal_width  = st.text_input('Petal Width (cm)', 'Type here')

    # store features in list (convert to float)
    try:
        f = [
            float(sepal_length),
            float(sepal_width),
            float(petal_length),
            float(petal_width)
        ]
    except:
        f = []

    # load model & scaler
    model = pickle.load(open("model", "rb"))

    scaler = pickle.load(open("scalersave", "rb"))

    # predict button
    pred = st.button('PREDICT 🌼')

    if pred:
        if f is None:
            st.error("Please enter valid numeric values")
        else:
            # scale input
            scaled_input = scaler.transform([f])

            # prediction
            prediction = model.predict(scaled_input)

            flowers = ['Setosa', 'Versicolor', 'Virginica']

            st.success(f'Predicted Iris Flower: **{prediction[0]}**')

            st.balloons()


# run app
main()