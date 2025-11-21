# import sys
# import os
# import time
# import streamlit as st

# # ------------------------------------
# # FIX: Allow imports from project root
# # ------------------------------------
# ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.append(ROOT_DIR)

# from backend.embed import build_vector_db
# from backend.rag_pipeline import answer_question

# UPLOADS_DIR = os.path.join(ROOT_DIR, "uploads")


# # ----------------------------
# # Streamlit UI
# # ----------------------------
# st.set_page_config(
#     page_title="UniAssist – AI Study Mentor",
#     page_icon="📚",
#     layout="wide"
# )

# st.title("📚 UniAssist – AI Study & Career Mentor")
# st.write("Your personal RAG-powered assistant that understands your uploaded notes.")


# # ----------------------------
# # File Upload Section
# # ----------------------------
# st.header("📂 Upload Notes (PDF / Images)")
# uploaded_files = st.file_uploader(
#     "Upload your study materials",
#     accept_multiple_files=True,
#     type=["pdf", "png", "jpg", "jpeg"]
# )

# if uploaded_files:
#     os.makedirs(UPLOADS_DIR, exist_ok=True)

#     for file in uploaded_files:
#         file_path = os.path.join(UPLOADS_DIR, file.name)

#         with open(file_path, "wb") as f:
#             f.write(file.getbuffer())

#     st.success(f"Uploaded {len(uploaded_files)} files successfully!")


# # ----------------------------
# # Build / Update Vector DB
# # ----------------------------
# if st.button("⚙️ Build / Update Knowledge Base"):
#     with st.spinner("Processing documents and updating vector database... This may take a moment."):
#         vectordb = build_vector_db()
#         time.sleep(1)

#     if vectordb:
#         st.success("✅ Knowledge Base Updated Successfully!")


# # ----------------------------
# # Chat Section
# # ----------------------------
# st.header("💬 Ask a Question")

# query = st.text_input("Type your question here (about ML, DSA, OS, CN, Java, etc.)")

# if st.button("Ask"):
#     if not query.strip():
#         st.warning("Please enter a question.")
#     else:
#         with st.spinner("Thinking using your notes..."):
#             answer, sources = answer_question(query)

#         st.subheader("🧠 Answer")
#         st.write(answer)

#         st.subheader("📁 Sources Used")
#         if sources:
#             for src in sources:
#                 st.write(f"- {src}")
#         else:
#             st.write("No matching sources found.")


# # Footer
# st.markdown("---")
# st.caption("Powered by • LangChain • ChromaDB • Sentence-Transformers • Llama3.1 via Ollama")
# st.caption("✨ Developed by Anuradha")


# # ----------------------------
# # DL & RL Important Questions
# # ----------------------------
# st.header("🎯 Important Questions for IAT (DL & RL)")

# if st.button("Generate Important Questions"):
#     with st.spinner("Fetching important topics from your DL & RL notes..."):
#         answer, src = answer_question("Give important DL and RL exam questions.")
#     st.write(answer)
#     st.write("Sources:", src)




# # ----------------------------
# # Algorithm + Code Extractor Section
# # ----------------------------
# st.header("🧩 Algorithm & Code Extractor (From PDF Only)")

# algo_query = st.text_input("Enter algorithm/topic name (e.g., CNN algorithm, RSA algorithm, Q-learning):")

# if st.button("Get Algorithm / Code"):
#     if not algo_query.strip():
#         st.warning("Please enter a topic.")
#     else:
#         with st.spinner("Searching your notes for algorithm/code..."):
#             answer, sources = answer_question(f"Extract algorithm and code for: {algo_query}")

#         st.subheader("📘 Extracted Content")
#         st.write(answer)

#         st.subheader("📁 Sources Used")
#         if sources:
#             for s in sources:
#                 st.write(f"- {s}")
#         else:
#             st.write("No sources found.")







import sys
import os
import time
import streamlit as st

# ------------------------------------
# FIX: Allow imports from project root
# ------------------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

from backend.embed import build_vector_db
from backend.rag_pipeline import answer_question

UPLOADS_DIR = os.path.join(ROOT_DIR, "uploads")

# ----------------------------
# Custom Pastel Theme + Animation
# ----------------------------
pastel_style = """
<style>

body {
    background-color: #fdeef4 !important; /* baby pink */
}

.main {
    background-color: #fdeef4 !important;
}

/* Card Beautification */
.stCard {
    background: #e3f5ff; /* baby blue */
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0px 4px 18px rgba(0,0,0,0.08);
    animation: fadeIn 0.9s ease-in-out;
}

/* Title and headings */
h1, h2, h3 {
    color: #6b4ba1 !important; /* pastel lavender */
    font-weight: 800 !important;
}

/* Buttons */
.stButton>button {
    background-color: #ffaad9;
    color: white;
    border-radius: 12px;
    padding: 10px 24px;
    border: none;
    font-weight: 600;
    transition: 0.3s ease;
}
.stButton>button:hover {
    background-color: #ff8ec6;
    transform: scale(1.06);
}

/* Text Input */
.stTextInput>div>div>input {
    border-radius: 10px;
    border: 2px solid #ffaad9;
}

/* File Uploader */
.css-1t1j96h {
    background-color: #fff0f7 !important;
}

/* Fade animation */
@keyframes fadeIn {
    0% { opacity: 0; transform: translateY(12px); }
    100% { opacity: 1; transform: translateY(0px); }
}

</style>
"""

st.markdown(pastel_style, unsafe_allow_html=True)

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="UniAssist – AI Study Mentor",
    page_icon="📚",
    layout="wide"
)

st.title("📚 UniAssist – AI Study & Career Mentor")



# ----------------------------
# File Upload Section
# ----------------------------
st.header("📂 Upload Notes (PDF / Images)")
uploaded_files = st.file_uploader(
    "Upload your study materials",
    accept_multiple_files=True,
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded_files:
    os.makedirs(UPLOADS_DIR, exist_ok=True)

    for file in uploaded_files:
        file_path = os.path.join(UPLOADS_DIR, file.name)

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

    st.success(f"Uploaded {len(uploaded_files)} files successfully! 🌸")


# ----------------------------
# Build / Update Vector DB
# ----------------------------
if st.button("⚙️ Build / Update Knowledge Base"):
    with st.spinner("Processing your beautiful notes... hold on 💗"):
        vectordb = build_vector_db()
        time.sleep(1)

    if vectordb:
        st.success("✨ Knowledge Base Updated Successfully!")


# ----------------------------
# Chat Section
# ----------------------------
st.header("💬 Ask a Question")

query = st.text_input("Type your question here (about ML, DSA, OS, CN, Java, etc.):")

if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking using your notes... 🧠💭"):
            answer, sources = answer_question(query)

        st.markdown('<div class="stCard">', unsafe_allow_html=True)
        st.subheader("🧠 Answer")
        st.write(answer)
        st.markdown('</div>', unsafe_allow_html=True)

        st.subheader("📁 Sources Used")
        if sources:
            for src in sources:
                st.write(f"- {src}")
        else:
            st.write("No matching sources found.")


# Footer
st.markdown("---")
st.caption("Powered by • LangChain • ChromaDB • Sentence-Transformers • Llama3.1 via Ollama")
st.caption("✨ Developed with 💗 by Anuradha")


# ----------------------------
# DL & RL Important Questions
# ----------------------------
st.header("🎯 Important Questions for IAT (DL & RL)")

if st.button("Generate Important Questions"):
    with st.spinner("Fetching important DL & RL questions just for you 💙..."):
        answer, src = answer_question("Give important DL and RL exam questions.")
    
    st.markdown('<div class="stCard">', unsafe_allow_html=True)
    st.write(answer)
    st.markdown('</div>', unsafe_allow_html=True)

    st.write("Sources:", src)


# ----------------------------
# Algorithm + Code Extractor Section
# ----------------------------
st.header("🧩 Algorithm & Code Extractor (From PDF Only)")

algo_query = st.text_input("Enter algorithm/topic name (e.g., CNN algorithm, RSA algorithm, Q-learning):")

if st.button("Get Algorithm / Code"):
    if not algo_query.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Searching for algorithm/code inside your PDFs... 🔍✨"):
            answer, sources = answer_question(f"Extract algorithm and code for: {algo_query}")

        st.markdown('<div class="stCard">', unsafe_allow_html=True)
        st.subheader("📘 Extracted Content")
        st.write(answer)
        st.markdown('</div>', unsafe_allow_html=True)

        st.subheader("📁 Sources Used")
        if sources:
            for s in sources:
                st.write(f"- {s}")
        else:
            st.write("No sources found.")
