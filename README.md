# ❤️ Heart Disease Prediction System

A Machine Learning-based web application that predicts the likelihood of heart disease using patient medical information. This project uses a **Support Vector Machine (SVM)** classifier and **Streamlit** to provide an interactive prediction interface.

## 🚀 Live Demo

[https://heartdiseasepredictorgit-zwpxrh24se3sri6bgerdz3.streamlit.app/]()

## 📌 Project Overview

Heart disease is one of the major health concerns worldwide. Early identification of potential risk can help people seek appropriate medical attention.

This project aims to build a machine learning model that analyzes medical attributes and predicts whether a patient may have heart disease.

Users can enter patient information through a simple web interface and receive a prediction from the trained model.

## ✨ Features

- Predict heart disease using a trained SVM model.
- Interactive web interface built with Streamlit.
- Accepts 11 patient medical attributes.
- Displays prediction results.
- Displays heart disease class probability when supported by the model.
- Simple and user-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| Joblib | Model serialization |
| Streamlit | Frontend and web application |

## 📊 Input Features

The model uses the following 11 features:

| Feature | Description |
|---|---|
| Age | Age of the patient |
| Sex | Patient's sex |
| ChestPainType | Type of chest pain |
| RestingBP | Resting blood pressure |
| Cholesterol | Serum cholesterol level |
| FastingBS | Fasting blood sugar |
| RestingECG | Resting electrocardiogram |
| MaxHR | Maximum heart rate |
| ExerciseAngina | Exercise-induced angina |
| Oldpeak | ST depression induced by exercise |
| ST_Slope | Slope of the peak exercise ST segment |

**Target Variable:** `HeartDisease`

- `0` = No Heart Disease
- `1` = Heart Disease

## 🤖 Machine Learning Model

Several machine learning algorithms were explored and evaluated during model development.

The Support Vector Machine (SVM) model was selected as the final model based on the evaluation performed during the project.

The trained model and its preprocessing pipeline are saved using Joblib.

## 📁 Project Structure

Heart-Disease-Prediction/
│
├── app.py
├── heart.csv
├── best_model.pkl
├── requirements.txt
├── README.md
└── Untitled.ipynb
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd heart-disease-prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

### 5. Open the application

The application will open in your browser at:

```text
http://localhost:8501
```

## 📦 Requirements

The project dependencies are listed in `requirements.txt`.

Main libraries:

```text
streamlit
pandas
numpy
joblib
scikit-learn==1.6.1
```

## 🔮 Future Improvements

- Compare additional machine learning algorithms.
- Improve model performance through hyperparameter tuning.
- Add interactive data visualization.
- Develop a prediction history feature.
- Improve the user interface and dashboard.
- Perform more extensive model validation.


## 👨‍💻 Author

**Farhan Azad**
Computer Science and Engineering Student
