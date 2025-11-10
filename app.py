import streamlit as st
import numpy as np
import cv2
from tensorflow.keras.models import load_model

# Charger le modèle entraîné
model = load_model('best_modele.h5')  # Remplacez par le chemin réel de votre modèle

st.title("Classification Cancer du Poumon")

uploaded_file = st.file_uploader("Choisissez une image pulmonaire", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Lire l'image
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (150, 150))
    img = img.reshape(1, 150, 150, 1) / 255.0

    st.image(img.reshape(150, 150), caption="Image chargée", channels="GRAY")

    # Prédiction
    pred = model.predict(img)
    classe = "Malignant" if pred[0][0] < 0.5 else "Normal"
    st.write(f"Prédiction : **{classe}** (score={pred[0][0]:.2f})")
