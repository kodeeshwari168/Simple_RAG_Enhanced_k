from pathlib import Path

from modules.file_validator import validate_file
from modules.file_loader import load_file
from modules.text_cleaner import clean_text
from modules.chunking import split_text
from modules.vector_store import add_documents
from modules.retriever import retrieve_context
from modules.llm import generate_answer


BASE_DIR = Path.cwd()
DATA_DIR = BASE_DIR / "data"


def process_document(file_path):

    print("\nProcessing document...")

    is_valid = validate_file(str(file_path))

    if not is_valid:
        print("Invalid document!")
        return

    text = load_file(str(file_path))

    cleaned_text = clean_text(text)

    chunks = split_text(cleaned_text)

    if not chunks:
        print("No text found in document.")
        return

    add_documents(chunks)

    print("Document processed successfully!")
    print("Total chunks stored:", len(chunks))


def ask_question(question):

    context = retrieve_context(question)

    if not context:
        print("No relevant information found.")
        return

    prompt = f"""
    Answer the question using only the context below.

    Context:
    {context}

    Question:
    {question}

    If the answer is not in the context, say:
    Information not found in the documents.
    """

    answer = generate_answer(prompt)

    print("\nAnswer:")
    print(answer)


def main():

    DATA_DIR.mkdir(exist_ok=True)

    print("===== SIMPLE RAG APPLICATION =====")

    file_name = input("Enter document name inside data folder: ")

    file_path = DATA_DIR / file_name

    process_document(file_path)

    while True:

        question = input("\nAsk your question (or type exit): ")

        if question.lower() == "exit":
            print("RAG application closed.")
            break

        ask_question(question)


if __name__ == "__main__":
    main()