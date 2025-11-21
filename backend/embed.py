import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads")
VECTOR_DIR = os.path.join(os.path.dirname(__file__), "..", "vectorstore")

# --- Detect subject from filename ---
def detect_subject(filename):
    name = filename.lower()
    if "bai701" in name:
        return "DL"      # Deep Learning & RL
    if "bai702" in name:
        return "ML"      # Machine Learning
    if "bad703" in name:
        return "DSP"     # DSP
    if "os" in name:
        return "OS"
    if "cn" in name:
        return "CN"
    return "GEN"

def build_vector_db():
    os.makedirs(VECTOR_DIR, exist_ok=True)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    docs = []
    for file in os.listdir(UPLOAD_DIR):
        if file.endswith(".pdf"):
            file_path = os.path.join(UPLOAD_DIR, file)

            loader = PyPDFLoader(file_path)
            pages = loader.load()

            subject = detect_subject(file)

            for p in pages:
                p.metadata["source"] = file
                p.metadata["subject"] = subject   # <-- important
                docs.append(p)

    vectordb = Chroma.from_documents(
        docs,
        embedding=embeddings,
        persist_directory=VECTOR_DIR
    )

    vectordb.persist()
    return vectordb
