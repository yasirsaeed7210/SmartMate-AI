
# 🤖 SmartMate AI
### Your Personal Intelligent Assistant

SmartMate AI is a web-based personal AI assistant built using Python, Streamlit, and Ollama. It uses the Qwen2.5 model to provide AI-powered conversations, remember personal information, understand PDF documents, and search the web.

## ✨ Features

- **AI Chatbot:** Chat with Qwen2.5 using Ollama.
- **Conversation History:** Create, switch between, and delete conversations.
- **Personal Memory:** Save and recall useful personal information.
- **PDF Understanding:** Upload PDF documents and ask questions about their content.
- **Web Search:** Retrieve online search results using DuckDuckGo.
- **Streaming Responses:** Display AI responses progressively.
- **MLflow Integration:** Track machine learning experiments.
- **Optuna Optimization:** Experiment with model temperature settings.
- **Dark UI:** Modern dark-themed Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Ollama | Local AI model runtime |
| Qwen2.5:1.5b | AI language model |
| SQLite | Conversation and memory storage |
| Requests | API communication |
| Pandas | Data handling |
| NumPy | Numerical computing |
| PyPDF | PDF text extraction |
| DuckDuckGo Search | Web search |
| MLflow | Experiment tracking |
| Optuna | Hyperparameter optimization |

## 📁 Project Structure

```text
SmartMate_AI/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── database/
│   └── memory.py
│
├── ml_experiments/
│   └── optimize.py
│
├── .streamlit/
│   └── config.toml
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/yasirsaeed7210/SmartMate-AI.git
```

### 2. Open the project folder

```bash
cd SmartMate-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama

Download Ollama from:

https://ollama.com/

### 7. Download the Qwen model

```bash
ollama pull qwen2.5:1.5b
```

### 8. Run SmartMate AI

```bash
streamlit run app/main.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🧪 MLflow Experiment Tracking

To run the optimization experiment:

```bash
python ml_experiments/optimize.py
```

To open the MLflow dashboard:

```bash
mlflow ui
```

Open:

```text
http://127.0.0.1:5000
```

## 💻 System Requirements

- Python 3.10 or newer (check package compatibility).
- Ollama installed.
- Qwen2.5:1.5b model downloaded.
- Internet connection for web search.
- 8 GB RAM recommended for this lightweight local setup.

## 🔮 Future Improvements

- Voice assistant integration.
- Advanced dashboard and analytics.
- Improved long-term memory.
- Better document understanding.
- More advanced AI model evaluation.

## 👨‍💻 Developer

**Muhammad Yasir Saeed**

GitHub: https://github.com/yasirsaeed7210

## 📄 License

This project is currently available for educational and portfolio purposes. A formal open-source license can be added separately.

## 👥 Team Members & Responsibilities

1. **Member 1:** Frontend Development, Streamlit UI Design, and Dark Theme Implementation.
2. **Member 2:** Ollama Integration, Qwen2.5 AI Model, and Streaming Chat Responses.
3. **Member 3:** SQLite Database, Chat History, Multiple Conversations, and Personal Memory Management.
4. **Member 4:** PDF Upload, PDF Text Extraction, and DuckDuckGo Web Search Integration.
5. **Member 5:** MLflow Experiment Tracking, Optuna Optimization, Testing, and GitHub Documentation.