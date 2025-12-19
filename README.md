# AI-Integrated Cyber Defense System (Email Phishing Module)

This repository contains the *Email Phishing Detection & Defense module* 

The system combines **machine learning, rule-based intelligence, and user-centric defense mechanisms** to detect and mitigate phishing attacks in real time.

---

## Module Overview

This module performs **end-to-end phishing defense**, including:

### Detection
- Email body + subject analysis (NLP)
- URL analysis (lexical, structural, homograph detection)
- Sender email behavior analysis
- AI-based risk scoring using multiple ML models
- Intelligent fusion engine for final decision

### Defense
- Risk-aware warnings
- Automatic quarantine for high-risk emails
- User override support (controlled access)
- Attachment-level defense decisions

---

## Models Used


| Component       | Technique                         |
|-----------------|-----------------------------------|
| Email Text      | TF-IDF + Logistic Regression      |
| URL Analysis    | Gradient Boosting                 |
| Sender Analysis | Gradient Boosting                 |
| Fusion Engine   | Weighted + Rule-based AI Logic    |


---

## System Performance

- **Overall System Accuracy**: ~90%
- **High Phishing Recall** (prioritized over false negatives)
- Robust against:
  - Homograph attacks
  - Look-alike domains
  - No-URL phishing emails
  - Malicious attachments

---

## GUI Features

- Basic modern inbox-style interface
- Real-time risk visualization
- Warning / Quarantine / Allow decisions
- User override support
- Quarantine viewer

---

## Project Structure

- models/ → ML model definitions
- preprocessing/ → Feature extraction logic
- training/ → Model training & evaluation
- defense/ → Defense & quarantine logic
- gui/ → User interface
- test/ → To test the defence logic

---

## Security & Privacy

- Trained models, scalers, datasets, databases, and quarantined content are **not uploaded** for security reasons.
- Only reproducible code and architecture are shared.

---

## Setup Instructions

```bash
pip install -r requirements.txt
notebook/experiments.ipynb





