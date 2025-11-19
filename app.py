import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-pro")

def get_gemini_response(prompt, image, user_input):
    response = model.generate_content([prompt, image[0], user_input])
    return response.text

def input_image_details(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        return [{
            "mime_type": uploaded_file.type,
            "data": bytes_data
        }]
    else:
        raise FileNotFoundError("No file uploaded")

# UI
st.set_page_config(page_title="Multi Language Invoice Extractor")
st.header("Multi Language Invoice Extractor")

user_input = st.text_input("Input Prompt:")

uploaded_file = st.file_uploader("Choose an image of the Invoice...", type=["jpg", "jpeg", "png"])

image = ""
if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

submit = st.button("Tell me about the invoice")

prompt = """
You are an expert in understanding invoices. 
We will upload an invoice image and you must answer questions about it.
"""

if submit:
    image_data = input_image_details(uploaded_file)
    response = get_gemini_response(prompt, image_data, user_input)
    st.subheader("The Response is:")
    st.write(response)
