# 🔍 AI Code Review Assistant

An intelligent code review tool that analyzes your code and provides
structured feedback using a large language model.

## 🛠️ Tech Stack

### Backend (Kaggle Notebook)
- **Model**: Mistral-Nemo-Instruct-2407 (mistralai)
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Tunneling**: ngrok (pyngrok)
- **ML Libraries**: PyTorch, Transformers (HuggingFace)
- **GPU**: NVIDIA Tesla T4 (Kaggle)
- **LangChain**: StructuredOutputParser, PromptTemplate

### Frontend (Local)
- **Framework**: Streamlit
- **HTTP Client**: Requests
- **Language**: Python 3.12

## 🚀 How to Run

### Step 1: Start the Backend (Kaggle)
1. Open the notebook on Kaggle
2. Enable GPU (T4)
3. Run all cells
4. Copy the ngrok Public URL

### Step 2: Start the Frontend (Local)
```bash
py -3.12 -m streamlit run app.py
```

### Step 3: Connect
1. Paste the ngrok URL + `/generate` in the sidebar
2. Enter API Key: `secret123`
3. Test connection
4. Paste your code and click Analyze!

## 💻 Supported Languages
C++, Python, Java, JavaScript, C#, Go, TypeScript, Rust

## ✨ Features
- Bug detection
- Code quality analysis  
- Line-by-line explanation
- Improvement suggestions
- Refactored code download