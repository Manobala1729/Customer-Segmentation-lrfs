# 🛍️ E-Commerce Customer Segmentation & Purchase Prediction (LRFS Model)

This project implements customer segmentation and purchase intent prediction for e-commerce shoppers using the LRFS model (Length, Recency, Frequency, Staying Rate), inspired by the IEEE paper:

> **Paper Title**: *LRFS: Online Shoppers’ Behavior-Based Efficient Customer Segmentation Model*  
> **Authors**: R. H. Khan et al.  
> **Published in**: IEEE Access, 2024  

---

## 🚀 Project Features

- 📊 Feature Engineering of LRFS from raw behavioral data  
- 🔍 Customer segmentation: Loyal, New, Passive, Potential  
- 🤖 Machine Learning model (Naive Bayes) to predict purchases  
- 🧠 Personalized marketing strategy based on segment  
- 🌐 Streamlit app for real-time prediction  
- 📁 Clean, modular, and production-ready code

---

## 📦 Dataset Used

We use the **Online Shoppers Intention Dataset** available publicly [on UCI ML Repo](https://archive.ics.uci.edu/ml/datasets/Online+Shoppers+Purchasing+Intention+Dataset), containing data from over 12,000 sessions.

---

## 📐 LRFS Feature Explanation

| Feature | Meaning |
|---------|---------|
| **L** (Length) | Time of association with the site (estimated using Month and Visitor Type) |
| **R** (Recency) | Time since the last visit (lower is more recent) |
| **F** (Frequency) | Number of page visits |
| **S** (Staying Rate) | Engagement score = PageValue × (1 − ExitRate) |

---

## 🧠 Model Used

We trained a **Naïve Bayes Classifier** using normalized LRFS features, which classifies customers based on purchase likelihood.

You can also test other models (Random Forest, XGBoost, etc.) for comparison (code included in the notebook).

---

## 🖥️ Streamlit Web App

A simple UI built with Streamlit where users input raw behavioral metrics and the model:

- Calculates LRFS
- Predicts purchase behavior
- Classifies customer type
- Suggests tailored marketing strategy

### ▶️ To Run:

```bash
streamlit run app.py
