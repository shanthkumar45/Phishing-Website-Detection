# 🕵️‍♂️ Phishing Website Detection System

![Banner](screenshots/banner.png)

[![Python](https://img.shields.io/badge/Python-3.10-blue)]()
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)]()
![Stars](https://img.shields.io/github/stars/shanthkumar45/phishing-website-detection)
![Forks](https://img.shields.io/github/forks/shanthkumar45/phishing-website-detection)

## Overview

This project is a **Phishing Website Detection System** built using **Machine Learning** and **Flask**. It analyzes website URLs, extracts key security features, and predicts whether a website is **Legitimate**, **Suspicious**, or **Phishing**. The system helps users avoid fraudulent websites by providing real-time classification and risk insights.

---

## ✨ Features

* URL-based and domain-based feature extraction
* SSL/HTTPS validation
* Machine Learning model prediction
* Rule-based phishing detection checks
* Flask-powered web interface
* User authentication (Login/Register)
* Dashboard with history tracking
* Real-time result classification with trust score

---

## Tech Stack

* **Python**
* **Flask** (Web Framework)
* **Scikit-learn** (Machine Learning)
* **HTML / CSS** (Frontend UI)
* **SQLite** (Database)
* **Joblib** (Model Saving/Loading)

---

## Folder Structure

```
PHISHINGDETECTOR/
│
├── app.py
├── train_model.py
├── ml_utils.py
├── model.pkl
├── dataset.csv
├── phishing.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│     └── style2.css
│
├── templates/
│     ├── base.html
│     ├── index.html
│     ├── login.html
│     ├── register.html
│     ├── dashboard.html
│     ├── history.html
│     └── result.html
│
└── screenshots/
      ├── home.png
      ├── result.png
      └── dashboard.png
```

---

## 🔍 How It Works

<details>
<summary><strong>Click to expand the detailed workflow</strong></summary>

1. User enters a URL.
2. System extracts features such as:

   * URL length
   * HTTPS presence
   * SSL certificate validity
   * IP in URL
   * Domain age
   * Suspicious keywords
3. Features are passed to the trained ML model.
4. Model returns classification.
5. Result is displayed with trust score and risk explanation.

---

</details>

## 🤖 Machine Learning Model

* Trained using a labeled phishing dataset.
* Features engineered using `ml_utils.py`.
* Algorithm used: **Random Forest** (or whichever you used).
* Saved using `joblib` and loaded in `app.py`.

### Accuracy Plot

(Add your generated accuracy plot here)

```
/screenshots/accuracy_plot.png
```

---

## 🚀 How to Run the Project

<details>
<summary><strong>Click to view installation steps</strong></summary>

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the Flask App

```
python app.py
```

### 3. Open in Browser

```
http://127.0.0.1:5000
```

---

</details>

## 📸 Screenshots

![Home Page](screenshots/home.png)
![Result Page](screenshots/result.png)
![Dashboard](screenshots/dashboard.png)


## Dataset

Contains URLs labeled as:

* `1` → Phishing
* `0` → Legitimate

Stored in: `dataset.csv`

---

## Future Enhancements

* Browser extension for real-time URL scanning
* Deep learning-based detection (LSTM/CNN)
* Visual similarity detection
* API version for integration

---

## License

This project is open-source under the **MIT License**.

---

## Author

**Shanthkumar**
Student • Machine Learning & Cybersecurity Enthusiast
GitHub: [shanthkumar45](https://github.com/shanthkumar45)

---
