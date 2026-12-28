import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

BASE_DIR = Path(__file__).resolve().parents[1]
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=True)


def get_embedding_model():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found in .env _file_")

    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )


def embed_text(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Text cannot be empty")

    model = get_embedding_model()
    return model.embed_query(text)


def embed_documents(texts):
    if not texts:
        return []

    model = get_embedding_model()
    return model.embed_documents(texts)

