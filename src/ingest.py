import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_PATH = "data/raw/node_docs"

def load_docs():
    loader = DirectoryLoader(
        DATA_PATH,
        glob="**/*.md",
        loader_cls=TextLoader
    )
    return loader.load()

def split_docs(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_documents(documents)

def main():
    print("Loading Node.js docs...")
    docs = load_docs()

    print(f"Loaded {len(docs)} documents")

    chunks = split_docs(docs)
    print(f"Created {len(chunks)} chunks")

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local("vectorstore")

    print("Vector store created successfully!")

if __name__ == "__main__":
    main()