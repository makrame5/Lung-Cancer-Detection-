# Lung Cancer Detection using Artificial Intelligence

This project utilizes deep learning to automatically detect lung tumors from medical images. It's a binary classification application that distinguishes between normal and malignant lung images.

## 📋 Table of Contents
- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Model Training](#-model-training)
- [Deployment](#-deployment)
- [Authors](#-authors)

## 🌟 Overview

This web application enables healthcare professionals to upload lung X-ray images and receive automated predictions regarding potential malignant tumors. The system uses a deep learning model trained on medical imaging data to provide real-time predictions.

## ✨ Features

- Intuitive drag-and-drop interface
- Real-time prediction
- Confidence score display
- Support for multiple image formats (JPG, JPEG, PNG)
- Pre-trained model included

## 📁 Project Structure

```
Lung_Cancer/
├── .venv/                 # Virtual environment
├── Dataset_Split/         # Split datasets (train/test/val)
├── The IQ-OTHNCCD lung cancer dataset/  # Complete dataset
├── Trainmodel.ipynb       # Model training notebook
├── app.py                 # Streamlit application
├── best_model.h5          # Pre-trained model
└── requirements.txt       # Project dependencies
```

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)
- Git (for cloning the repository)

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone 
   cd Lung_Cancer
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```

2. Open a browser and navigate to the displayed URL

3. Click "Browse files" to upload a lung X-ray image

4. The prediction will be displayed automatically with a confidence score

## 🏋️ Model Training

The model can be retrained or fine-tuned using the `Trainmodel.ipynb` notebook. This notebook contains all necessary code for:
- Data preprocessing
- Model training
- Performance evaluation
- Saving the trained model

## 🌐 Deployment

To deploy this application in production, you can use services like:
- Streamlit Sharing
- Heroku
- Google Cloud Run
- AWS Elastic Beanstalk

## 👥 Authors

- HIMEDI Makrame https://github.com/makrame5
- ELMORJANI Nouhaila  https://github.com/nouhaila-elmorjani

## 🙏 Acknowledgments

- IQ-OTHNCCD team for the dataset
- Open-source community for the libraries used

---

<div align="center">
  <p>Developed with ❤️ to help in early detection of lung cancer</p>
</div>
