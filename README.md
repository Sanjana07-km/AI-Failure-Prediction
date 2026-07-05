
# 🤖 AI Failure Prediction & Troubleshooting Assistant

An AI-powered industrial machine monitoring application that combines Machine Learning, SQL analytics, Retrieval-Augmented Generation (RAG), and Large Language Models to predict machine failures and provide intelligent maintenance recommendations.

## 🚀 Features

- Machine failure prediction using Random Forest
- Failure probability estimation and risk classification
- Interactive Streamlit dashboard
- Historical machine failure analytics using MySQL
- Failure rate analysis by machine type
- High tool-wear machine identification
- Retrieval-Augmented Generation (RAG)
- FAISS-based document retrieval
- AI-powered troubleshooting using Phi-3 Mini via Ollama
- Machine parameter visualization
- Downloadable AI maintenance report

## 🛠 Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Machine Learning | Scikit-learn, Random Forest |
| Database | MySQL 8.0 |
| SQL Integration | SQLAlchemy, PyMySQL |
| Data Analysis | Pandas, NumPy |
| Dashboard | Streamlit |
| Visualization | Matplotlib |
| RAG | FAISS, Sentence Transformers |
| LLM | Ollama, Phi-3 Mini |

## 📂 Project Structure

```text
AI-Failure-Prediction/
│
├── app.py
├── db_connection.py
├── sql_analytics.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── sql/
│   ├── schema.sql
│   ├── data_import.sql
│   ├── views.sql
│   └── analysis_queries.sql
│
├── src/
│   ├── prediction.py
│   ├── rag.py
│   └── llm.py
│
├── models/
├── notebooks/
├── data/
├── knowledge_base/
├── docs/
└── screenshots/
```

## 📊 SQL Database Analytics

The project uses MySQL to store and analyze industrial machine data.

### Database: `ai_failure_db`

Main tables:

- `ai4i2020` – Original machine dataset
- `ai4i2020_clean` – Deduplicated dataset
- `machine_data` – Machine parameters and failure labels
- `maintenance_history` – Sample maintenance records

### SQL Analysis

- Overall machine failure distribution
- Failure rate by machine type
- High tool-wear machine analysis
- Failure rate by tool-wear category
- Average machine parameters for failed and healthy machines
- Maintenance cost and downtime analysis
- Machine maintenance history

Three analytical views are included:

- `vw_failure_summary`
- `vw_machine_type_analysis`
- `vw_high_wear_machines`

The maintenance history currently contains five sample/demo records, not actual industrial maintenance records.

## 🧠 Machine Learning Workflow

1. Load and preprocess the AI4I 2020 dataset.
2. Prepare machine parameters for prediction.
3. Train the Random Forest classifier.
4. Predict machine failure.
5. Estimate failure probability.
6. Classify machine risk levels.

## 🔎 RAG and LLM Workflow

1. Load maintenance and troubleshooting documents.
2. Generate document embeddings using Sentence Transformers.
3. Store and retrieve relevant information using FAISS.
4. Pass retrieved context to Phi-3 Mini through Ollama.
5. Generate troubleshooting recommendations.

## ▶️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Sanjana07-km/AI-Failure-Prediction.git
cd AI-Failure-Prediction
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL

Create the database and tables using:

```text
sql/schema.sql
```

Import the AI4I dataset and configure the database credentials using a local `.env` file.

Example `.env` configuration:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=ai_failure_db
```

Never commit your `.env` file.

### 4. Configure Ollama

Install Ollama, then run:

```bash
ollama pull phi3:mini
```

### 5. Run the application

```bash
streamlit run app.py
```

## 📈 Dataset

This project uses the AI4I 2020 Predictive Maintenance Dataset.

The dataset contains industrial machine operating parameters, including:

- Air temperature
- Process temperature
- Rotational speed
- Torque
- Tool wear
- Machine failure labels

## 🔮 Future Improvements

- SHAP-based explainable AI
- Advanced predictive maintenance analytics
- Real-time machine monitoring
- Interactive Plotly visualizations
- Cloud deployment
- Expanded maintenance history integration

## 👩‍💻 Author

**Sanjana Krishnaswamy**

GitHub: https://github.com/Sanjana07-km
