import os
import json
from dotenv import load_dotenv
from langchain_openai import (
    AzureOpenAIEmbeddings,
    AzureChatOpenAI
)
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA

load_dotenv()

# Initialize LLM
llm = AzureChatOpenAI(
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    temperature=0
)

# Initialize Embeddings
embeddings = AzureOpenAIEmbeddings(
    azure_deployment=os.getenv(
        "AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
)

vector_store = None

def ingest_document(pdf_path: str):
    """Load PDF and store in ChromaDB"""
    global vector_store

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(documents)

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )

    return len(chunks)

def check_control(control: str, framework: str) -> dict:
    """Check single compliance control"""
    global vector_store

    if not vector_store:
        return {"error": "No document ingested yet"}

    prompt = f"""
    You are a {framework} compliance auditing expert.

    Review the uploaded company policy documents 
    and evaluate this control:

    CONTROL: {control}

    Respond ONLY in valid JSON format like this:
    {{
        "control": "{control}",
        "status": "MET or PARTIAL or NOT MET",
        "evidence": "quote from document or No evidence found",
        "gap": "what is missing or None",
        "recommendation": "specific action or Already compliant"
    }}

    Only return JSON. No extra text.
    """

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(
            search_kwargs={"k": 4}
        )
    )

    result = qa.invoke({"query": prompt})

    try:
        answer = result["result"].strip()
        if "```json" in answer:
            answer = answer.split("```json")[1].split("```")[0]
        elif "```" in answer:
            answer = answer.split("```")[1].split("```")[0]
        return json.loads(answer.strip())
    except:
        return {
            "control": control,
            "status": "PARTIAL",
            "evidence": result["result"],
            "gap": "Could not parse response",
            "recommendation": "Manual review needed"
        }

def run_full_audit(framework: str, controls: list) -> list:
    """Run all controls"""
    results = []
    for control in controls:
        result = check_control(control, framework)
        results.append(result)
    return results
