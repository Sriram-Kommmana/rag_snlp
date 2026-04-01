from dotenv import load_dotenv
load_dotenv()

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

print("Loading models... (only once)")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)

db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(search_kwargs={"k": 3})

llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0
)

print("System ready!\n")


def answer_query(query):
    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
        You are a helpful assistant for Node.js documentation.

        Answer the question using ONLY the context below.
        Give a clear and slightly detailed explanation.
        If possible, include examples.
        If the answer is not in the context, say "I don't know".

        Context:
        {context}

        Question:
        {query}
    """

    response = llm.invoke(prompt)

    return response.content