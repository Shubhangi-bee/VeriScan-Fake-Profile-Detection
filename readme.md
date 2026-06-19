# VeriScan — Fake Social Media Profile Detector

## Overview

**VeriScan** is a cybersecurity tool designed to detect suspicious Instagram profiles using machine learning and behavioral analysis.

The system analyzes profile characteristics and generates a **fake probability score**, helping users identify potentially fraudulent or scam accounts.

Instead of simply labeling profiles as fake or real, VeriScan provides **explainable risk signals** such as unusual follower ratios, suspicious bio keywords, and abnormal profile behavior.

This project was built as a **hackathon prototype focused on social engineering and online scam prevention**.

---

## Features

### Machine Learning Fake Profile Detection

A trained ML model analyzes profile features and predicts the probability that an account is fake.

### Behavioral Risk Analysis

VeriScan evaluates multiple suspicious signals including:

* Follower-to-following ratio
* Profile completeness
* Posting activity
* External links
* Profile picture presence

### Bio Keyword Threat Scanner

The system scans profile bios for common scam keywords such as:

* crypto
* forex
* investment
* guaranteed profit
* DM for details

These keywords generate a **Bio Suspicion Score**.

### Explainable Risk Report

Instead of just giving a prediction, VeriScan highlights:

* Red flags detected
* Suspicious keywords
* Behavioral anomalies

### Profile Comparison

The scanned profile is compared with a **typical legitimate account pattern** to show how it differs.

---

## Example Output

Fake Probability: 78%
Risk Level: HIGH

Possible Red Flags:

* Very high following count
* Low follower ratio
* Suspicious keywords detected in bio
* Very short profile description

---

## Tech Stack

* **Python**
* **Streamlit**
* **Scikit-learn**
* **Pandas**
* **NumPy**

---

## Machine Learning Model

The model was trained on an Instagram fake account dataset containing features such as:

* profile_pic
* nums_length_username
* fullname_words
* nums_length_fullname
* name_equals_username
* description_length
* external_url
* private
* posts
* followers
* follows

The model outputs the **probability that a profile is fake**.

---

## Project Structure

```
veriscan/
│
├── app.py
├── train_model.py
├── model.pkl
├── suspicious_words.py
├── train.csv
├── test.csv
├── requirements.txt
└── README.md
```

---

## How to Run Locally

1. Clone the repository

```
git clone https://github.com/yourusername/veriscan.git
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the app

```
streamlit run app.py
```

---

## Live Demo

Deployed using **Streamlit Community Cloud**.

Example link:

```
https://veriscan.streamlit.app
```

---

## Future Improvements

* Real Instagram API integration
* Scam network detection
* Browser extension for real-time scanning
* Cross-platform support (X, LinkedIn, Telegram)
* Advanced NLP-based bio analysis

---

## Disclaimer

This project is a **research prototype built for educational and hackathon purposes only**.
It does not access real Instagram data and relies on simulated profile inputs.

---

## Author

Built by **CyberX** for a cybersecurity hackathon - SANDBOX V 2.0.
