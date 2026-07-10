#  ClimAlert - AI Based Weather Advisory System

An AI-powered weather advisory web application that provides real-time weather information and intelligent weather recommendations using Machine Learning.

---

##  Project Overview

ClimAlert is a Flask-based web application that fetches live weather data from the OpenWeatherMap API and generates weather advice using Machine Learning models.

The application predicts suitable weather advice based on:
-  Temperature
-  Humidity
-  Weather Condition

using a trained **Random Forest** model (along with a Decision Tree model during development).

---

##  Features

-  Search weather by city name
-  Live temperature updates
-  Humidity information
-  Current weather condition
-  AI-generated weather advice
-  Clean and user-friendly interface
-  Fast predictions using Machine Learning

---

##  Tech Stack

### Frontend
- HTML5
- CSS3

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Decision Tree Classifier
- Random Forest Classifier

### API
- OpenWeatherMap API

### Other Libraries
- Pandas
- Joblib
- Requests

---

##  Machine Learning Workflow

1. Created a weather dataset.
2. Preprocessed categorical weather conditions using Label Encoding.
3. Trained:
   - Decision Tree Classifier
   - Random Forest Classifier
4. Saved trained models using Joblib.
5. Integrated the trained model into the Flask application.
6. Predicted AI weather advice from real-time weather data.

---

##  Project Structure

```
ClimAlert/
│
├── app.py
├── train_model.py
├── weather_dataset.csv
├── README.md
├── requirements.txt
│
├── models/
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── condition_encoder.pkl
│   └── advice_encoder.pkl
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── cloud.jpg
```

---

##  How to Run

### 1. Clone the repository

```bash
git clone https://github.com/GargiGhode477/ClimAlert.git
```

### 2. Navigate to the project folder

```bash
cd ClimAlert
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your OpenWeatherMap API key

Open `app.py` and replace:

```python
API_KEY = "YOUR_OPENWEATHER_API_KEY"
```

with your own API key.

### 5. Train the Machine Learning models (if required)

```bash
python train_model.py
```

### 6. Run the Flask application

```bash
python app.py
```

### 7. Open in your browser

```
http://127.0.0.1:5000
```

---

##  Future Improvements

- Weather forecasting
- Air Quality Index (AQI)
- Wind speed analysis
- UV Index recommendations
- Multi-day weather prediction
- Voice-based weather assistant
- Mobile responsive interface

---

##  Acknowledgements

This project was developed as part of my learning journey in Machine Learning and Flask.

I used **ChatGPT** as a learning and development assistant for understanding concepts, debugging issues, and improving the implementation. The project was built, customized, tested, and integrated by me.

---

## 👩‍💻 Developed By

**Gargi Ghode**

Electronics and Computer Science Engineering Student

Passionate about Artificial Intelligence, Machine Learning, Web Development, and building real-world technology solutions.

---

⭐ If you like this project, consider giving it a star!
