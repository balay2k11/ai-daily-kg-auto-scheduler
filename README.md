# 🧠 AI Daily Updates - Auto Scheduler + Streamlit UI

## 🚀 Features
- Auto fetch AI news every 24 hours
- Manual fetch button
- News displayed in same web page
- Stored in Neo4j Knowledge Graph

---

## 🔹 Setup

### 1️⃣ Create Virtual Environment
python -m venv ai_updates

### 2️⃣ Activate
Windows:
ai_updates\Scripts\activate

Mac/Linux:
source ai_updates/bin/activate

### 3️⃣ Install Requirements
pip install -r requirements.txt

### 4️⃣ Update .env file
Add Neo4j password and News API key

### 5️⃣ Start Neo4j Database

### 6️⃣ Run App
streamlit run app.py

App runs at:
http://localhost:8501

Auto scheduler runs every 24 hours in background.
