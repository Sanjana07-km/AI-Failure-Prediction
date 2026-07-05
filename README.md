# 🤖 AI Failure Prediction & Troubleshooting Assistant

An AI-powered application that predicts industrial machine failures using Machine Learning and provides intelligent maintenance recommendations using Retrieval-Augmented Generation (RAG) and a Large Language Model (Phi-3 Mini via Ollama).

---

## 🚀 Features

- Machine Failure Prediction using Random Forest
- Failure Probability Estimation
- Risk Level Classification
- Interactive Streamlit Dashboard
- Retrieval-Augmented Generation (RAG)
- AI-powered Troubleshooting using Phi-3 Mini
- Machine Parameter Visualization
- Downloadable AI Maintenance Report

---

## 🛠 Technologies Used

- Python
- Streamlit
- Scikit-Learn
- Random Forest
- FAISS
- Sentence Transformers
- Ollama
- Phi-3 Mini
- Pandas
- Matplotlib

---

## 📂 Project Structure

```
AI-Failure-Prediction
│
├── app.py
├── requirements.txt
├── README.md
│
├── models
├── src
├── notebooks
├── knowledge_base
└── data
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Failure-Prediction.git
```

Move into the project:

```bash
cd AI-Failure-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Ollama:

```bash
ollama serve
```

Download the model:

```bash
ollama pull phi3:mini
```

Run the application:

```bash
streamlit run app.py
```

---

## 📊 Workflow

1. User enters machine parameters.
2. Random Forest predicts machine failure.
3. Failure probability is calculated.
4. Relevant maintenance documents are retrieved using FAISS.
5. Phi-3 Mini generates maintenance recommendations.
6. User can download the AI-generated report.

---

## 📌 Future Improvements

- SHAP Explainable AI
- Plotly Interactive Charts
- Machine Health Score
- PDF Report Generation
- Cloud Deployment

---

## 👩‍💻 Author

**Sanjana Krishnaswamy**