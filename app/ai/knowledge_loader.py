from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document



def load_knowledge():
    docs = [
        Document(page_content="Healthy weight loss is 0.5 to 1 kg per week."),
        Document(page_content="A safe calorie deficit is 15 to 25 percent of TDEE."),
        Document(page_content="Protein intake for fat loss is 1.6 to 2.2 grams per kg body weight."),
        Document(page_content="BMI between 18.5 and 24.9 is considered normal."),
        Document(page_content="Strength training preserves muscle during fat loss."),
        Document(page_content="Walking and cardio help burn calories safely."),
    ]

    embeddings = OllamaEmbeddings(model="mistral")

    db = Chroma.from_documents(
        docs,
        embeddings,
        persist_directory="./chroma_db"
    )

    db.persist()
