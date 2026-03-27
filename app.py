import os
import streamlit as st
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI

# Set API Key
os.environ["OPENAI_API_KEY"] = "your-api-key"

st.set_page_config(page_title="AI Document Q&A", layout="wide")
st.title("📄 AI-Powered Document Q&A System")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully!")

    # Load PDF
    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

    # Split text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = text_splitter.split_documents(documents)

    # Embeddings
    embeddings = OpenAIEmbeddings()

    # Vector store
    db = FAISS.from_documents(chunks, embeddings)

    # Question input
    question = st.text_input("Ask a question about your document:")

    if question:
        # Retrieve relevant docs
        docs = db.similarity_search(question)

        # LLM
        llm = ChatOpenAI()

        response = llm.invoke(
            f"Answer based on context: {docs}\n\nQuestion: {question}"
        )

        st.subheader("📌 Answer:")
        st.write(response.content)
