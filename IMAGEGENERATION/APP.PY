import requests
import streamlit as st
prompt = st.text_input("Enter your prompt for generating image: ")
url = "https://image.pollinations.ai/prompt/" + requests.utils.quote(prompt)
image = requests.get(url).content
with open("streamlit image.jpg", "wb") as f:
    f.write(image)
st.image("streamlit image.jpg")