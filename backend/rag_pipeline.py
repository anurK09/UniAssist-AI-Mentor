import os
from langchain_ollama import OllamaLLM
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableMap, RunnablePassthrough

VECTOR_DIR = os.path.join(os.path.dirname(__file__), "..", "vectorstore")

def detect_subject_from_query(q):
    q = q.lower()
    if any(x in q for x in ["cnn", "rnn", "relu", "convolution"]):
        return "DL"
    if any(x in q for x in ["regression", "svm", "clustering", "naive", "bayes"]):
        return "ML"
    if any(x in q for x in ["filter", "fft", "sampling", "dsp"]):
        return "DSP"
    if any(x in q for x in ["deadlock", "scheduling", "os", "process"]):
        return "OS"
    if any(x in q for x in ["network", "tcp", "ip", "protocol"]):
        return "CN"
    return None  # fallback

def load_vectorstore():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return Chroma(persist_directory=VECTOR_DIR, embedding_function=embeddings)

def answer_question(query):
    vectordb = load_vectorstore()

    subject = detect_subject_from_query(query)

    if subject:
        retriever = vectordb.as_retriever(
            search_kwargs={
                "k": 4,
                "filter": {"subject": subject}
            }
        )
    else:
        retriever = vectordb.as_retriever(search_kwargs={"k": 4})

    llm = OllamaLLM(model="llama3.1")

    template = """
You are UniAssist, an academic AI tutor.

STRICT RULES:
- Use ONLY the content present in the context.
- Do NOT generate new algorithms or code.
- Do NOT guess or create missing information.
- If something is NOT in the context, you must say it clearly.

FORMAT:

1️⃣ Context-Based Answer  
- Answer strictly using context.  
- If not found: "This topic is not available in your uploaded notes."

2️⃣ Algorithm (ONLY if present in context)  
- Extract algorithm steps exactly as written.  
- If missing: "Algorithm steps are not available in your uploaded notes."

3️⃣ Code Snippet (ONLY if present in context)  
- Extract code exactly word-for-word.  
- If missing: "Code snippet is not available in your uploaded notes."

4️⃣ Simple Explanation (ONLY if present in context)  
- Summarize only if explanation exists in notes.  
- If missing: "Simple explanation is not available in your uploaded notes."

--------------------

Context:
{context}

Question:
{question}

Return all 4 sections.
"""


    prompt = PromptTemplate(input_variables=["context", "question"], template=template)

    chain = (
        RunnableMap({
            "context": retriever,
            "question": RunnablePassthrough(),
        })
        | prompt
        | llm
    )

    docs = retriever.invoke(query)
    sources = list({d.metadata["source"] for d in docs})

    answer = chain.invoke(query)

    return answer, sources
