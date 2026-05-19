# ☀️ Smart Energy & Traffic Monitoring Pipeline

A predictive data pipeline and interactive dashboard that fetches real-time weather APIs to forecast local solar energy yield in Koblenz, Germany. 

**Live Demo:** [Insert your Streamlit URL here later]

## 🛠 Tech Stack
* **Language:** Python
* **Data Ingestion:** `requests`, Open-Meteo API
* **Data Processing:** `pandas`, SQLite3
* **Machine Learning:** `scikit-learn` (Linear Regression)
* **Web UI / Deployment:** `streamlit`, Streamlit Community Cloud

## 🏗 System Architecture

```mermaid
graph TD;
    A[Open-Meteo API] -->|JSON Data| B(fetch_data.py);
    B -->|Clean & Format| C[(energy_data.db SQLite)];
    C -->|Train Model| D[train_model.py Scikit-Learn];
    D -->|Export| E((solar_model.joblib));
    C -->|Query| F[app.py Streamlit Dashboard];
    E -->|Inference| F;
