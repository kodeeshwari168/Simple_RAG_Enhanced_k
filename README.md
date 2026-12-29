# Simple RAG Enhanced

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) application.
It retrieves relevant information from documents and generates answers using an LLM.

## Technologies Used
- Python
- Gemini API
- LangChain
- Watchdog
- Vector Database

## Features
- PDF document processing
- DOCX document processing
- Text chunking
- Embedding generation
- Vector storage
- Similarity-based retrieval
- LLM answer generation
- File watcher for new and modified documents
- File format validation

## How to Run

1. Activate the virtual environment.
2. Install dependencies from requirements.txt.
3. Configure the Gemini API key in the .env file.
4. Run:

   python app.py

## Testing
- PDF processing: Passed
- DOCX processing: Passed
- Invalid file validation: Passed
- File watcher detection: Passed
- File modification detection: Passed
- RAG question answering: Passed