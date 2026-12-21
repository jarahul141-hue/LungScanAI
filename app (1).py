import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np

# Load model
@st.cache_resource
def get_model():
    return tf.keras.models.load_model('pneumonia_model.h5')

    model = get_model()

    st.title("Pneumonia Detection")

    uploaded_file = st.file_uploader("Choose an X-ray...", type=["jpg", "png"])
