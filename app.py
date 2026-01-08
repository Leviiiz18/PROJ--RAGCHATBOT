from dotenv import load_dotenv
load_dotenv()

from flask import Flask, request, jsonify, render_template
import os
import requests

from processing.pdf_loader import load_pdf
from processing.chunker import chunk_text
from embeddings.vector_store import create_vector_store
from rag.retriever import retrieve_docs

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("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")
VECTOR_DB = None


@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# UPLOAD PDF
# -------------------------
@app.route("/upload", methods=["POST"])
def upload():
    global VECTOR_DB

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    os.makedirs("data/raw_pdfs", exist_ok=True)
    path = os.path.join("data/raw_pdfs", file.filename)
    file.save(path)

    text = load_pdf(path)
    chunks = chunk_text(text)
    VECTOR_DB = create_vector_store(chunks)

    return jsonify({"message": "PDF uploaded and indexed"})


# -------------------------
# CHAT (LLM CALL HERE)
# -------------------------
@app.route("/chat", methods=["POST"])
@app.route("/chat", methods=["POST"])
def chat():
    global VECTOR_DB

    if not OPENROUTER_API_KEY:
        return jsonify({"answer": "OPENROUTER_API_KEY not set"}), 500

    if VECTOR_DB is None:
        return jsonify({"answer": "Please upload a PDF first"}), 400

    data = request.get_json(silent=True)
    if not data or "question" not in data:
        return jsonify({"answer": "Invalid request"}), 400

    question = data["question"]

    docs = retrieve_docs(VECTOR_DB, question)
    context = " ".join([d.page_content for d in docs])

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://127.0.0.1:5000",
        "X-Title": "RAG Chatbot"
    }

    payload = {
        "model": "x-ai/grok-3-beta",
        "messages": [
            {"role": "system", "content": "Answer using only the provided context."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        result = response.json()
    except Exception as e:
        return jsonify({"answer": f"Request failed: {str(e)}"}), 500

    if "error" in result:
        return jsonify({"answer": f"LLM Error: {result['error']}"}), 500

    if "choices" not in result:
        return jsonify({"answer": f"Unexpected response: {result}"}), 500

    return jsonify({"answer": result["choices"][0]["message"]["content"]})

if __name__ == "__main__":
    app.run(debug=True)
