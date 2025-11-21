📚 UniAssist – AI Study & Career Mentor

A Personalized RAG System for Students (Built by Anuradha 💙)

UniAssist is a RAG-powered study assistant that helps students quickly extract answers, algorithms, summaries, and important questions from their own uploaded notes.
It supports PDFs & images, and works offline using ChromaDB, HuggingFace embeddings, and Ollama Llama 3.1 for generation.

✨ Features
📂 Upload Notes

Upload multiple PDFs or images containing your study material.

⚙️ Build Vector Database

Process & embed documents into ChromaDB for semantic search.

💬 Ask Questions

Ask any question related to:

ML

DL & RL

DSA

OS

CN

DSP

Java, Python

Any topic present inside the uploaded notes

UniAssist answers strictly using PDF content (no hallucinations).

🎯 Important IAT Questions (DL & RL)

Automatically extracts exam-focused questions based on your notes.

🧩 Algorithm & Code Extractor

Given a topic like "RSA algorithm", it extracts:

Context-based explanation

Step-by-step algorithm

Code snippet (if available in your notes)

Very simple explanation

Source PDF name

🎨 Beautiful UI

Soft pastel theme (baby pink + baby blue) with smooth animations using Streamlit.

🧠 Tech Stack
Component	Technology
Language	Python
LLM	Llama 3.1 (Ollama)
Embeddings	HuggingFace MiniLM-L6
Vector DB	ChromaDB
Framework	Streamlit
RAG Pipeline	LangChain
📁 Project Structure
uniassist/
│
├── backend/
│   ├── embed.py
│   ├── ingest.py
│   ├── rag_pipeline.py
│   ├── personalizer.py
│   └── utils.py
│
├── frontend/
│   └── app.py
│
├── uploads/           ← user PDFs & images
├── vectorstore/       ← ChromaDB files
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

🚀 How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Start Ollama (required for Llama 3.1)

Download from: https://ollama.com/download

Then run:

ollama pull llama3.1

3️⃣ Launch Streamlit App
streamlit run frontend/app.py

🧪 How It Works Internally

Uploads are saved to /uploads

build_vector_db() extracts text → chunks it → embeds into ChromaDB

Query is passed through a subject detector

The retriever selects PDFs from relevant subject only

LLM generates answer strictly from your notes