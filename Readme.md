# 📩 Spam Detector - Machine Learning Project

A simple Machine Learning app that detects whether a message is **SPAM** or **HAM** (normal).

## 🎯 What it does
Type any message, and the model will tell you if it's spam or a normal message.

## 📊 Model Performance
| Model | Accuracy | Spam Recall |
| --- | --- | --- |
| Naive Bayes | 96.00% | 72% |
| **Logistic Regression** | **96.77%** | **77%** |

Logistic Regression was chosen as the final model because it caught more spam and never misclassified normal messages.

## 🛠️ How it works
1. **Data:** 5,572 SMS messages (ham + spam)
2. **Text to Numbers:** TF-IDF Vectorizer
3. **Model:** Logistic Regression
4. **Saved as:** `spam_detector.pkl` + `vectorizer.pkl`

## 🚀 How to run locally
```bash
pip install -r requirements.txt
streamlit run app.py

 Live DemoTry it here: 'https://spam-detector-5c3pq2cpyaagghxtwp2dgv.streamlit.app/'
 
 📁 Files
 app.py : Streamlit app
 spam_detector.pkl :Trained Logistic Regression model
 vectorizer.pkl : TF-IDF vectorizer
 requirements.txt : Dependencies
 spam.csv : dataset gotten from kaggle.com
 Readme.md : rundown on what the model is about
 
🧪 ExampleInput: Congratulations! You have won a FREE prize. Call now!
Output: 🚫 SPAMInput: Hey, are we still meeting for lunch tomorrow?
Output: ✅ HAM - Normal message👤 AuthorBuilt as a Machine Learning project using Python, Scikit-Learn, and Streamlit.