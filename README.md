# PROJ--RAGCHATBOT
# 🤖 RAG Chatbot – Document Question Answering System

A **Retrieval-Augmented Generation (RAG)** based chatbot that allows users to **upload PDF documents and ask questions**.  
The system retrieves relevant content from the document using **vector similarity search** and generates accurate answers using a **Large Language Model (LLM)** via **OpenRouter**.

---

## 🖼️ Project Demo

![RAG Chatbot UI](4aa78802-085c-49fc-8a8b-acb583174a1d.png)

---

## 🚀 Features

- Upload PDF documents  
- Automatic text extraction from PDFs  
- Text chunking for efficient retrieval  
- Vector embeddings using Sentence Transformers  
- Fast similarity search using FAISS  
- Context-aware answers using LLM  
- Clean HTML + Tailwind CSS frontend  
- Flask-based backend API  

---

## 🧠 How It Works

1. User uploads a PDF file  
2. Text is extracted from the document  
3. Text is split into small chunks  
4. Chunks are converted into vector embeddings  
5. FAISS retrieves the most relevant chunks  
6. Retrieved context is sent to the LLM  
7. LLM generates a grounded answer  

---
## 📂 Project Structure

```text
rag_chatbot/
│
├── backend/
│   ├── app.py
│   ├── 
│   ├── processing/
│   │   ├── pdf_loader.py
│   │   └── chunker.py
│   ├── embeddings/
│   │   └── vector_store.py
│   ├── rag/
│   │   └── retriever.py
│   └── templates/
│       └── index.html
│
├──  4aa78802-085c-49fc-8a8b-acb583174a1d.png
│
├──
└── README.md
## 🛠️ Tech Stack

- **Backend:** Python, Flask  
- **Frontend:** HTML, Tailwind CSS  
- **Vector Database:** FAISS  
- **Embeddings:** Sentence Transformers  
- **LLM Provider:** OpenRouter (Grok / GPT models)  
- **PDF Processing:** PyPDF  

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot

Create Virtual Environment
python -m venv venv
venv\Scripts\activate
OPENROUTER_API_KEY=your_openrouter_api_key
cd backend
python app.py
## 📌 Usage

- Upload a PDF document  
- Enter a question related to the document  
- Click **Ask**  
- Receive an answer generated using retrieved context from the PDF  

---

## 🎓 Use Cases

- Research paper analysis  
- Study material Q&A  
- Technical documentation querying  
- Legal and policy document understanding  

---

## 🧪 Limitations

- Answers are limited to the uploaded document content  
- Large PDFs may take longer to process  
- Requires a valid OpenRouter API key  

---

## 🔮 Future Improvements

- Multi-document support  
- Source citations with page numbers  
- Chat history memory  
- Streaming responses  
- User authentication  
- Cloud deployment  

---

## 📜 License

This project is created for **educational and research purposes only**.

---

## 👤 Author

**RUDRA**  
AI / ML Enthusiast

