# MedRAG-AI

### AI-Powered Medical Question Answering Using Retrieval-Augmented Generation

MedRAG-AI is an AI-powered medical chatbot that uses Retrieval-Augmented Generation (RAG) to answer medical questions using information retrieved from medical reference documents.

It combines semantic search, vector embeddings, document reranking, and Google's Gemini LLM to generate context-aware responses with relevant medical source references.

## Features

- Medical Question Answering
- PDF Document Processing
- Semantic Search using HuggingFace Embeddings
- Retrieval-Augmented Generation (RAG)
- Cross-Encoder Document Reranking
- Medical Source References
- Conversation History
- Safety-Oriented Responses

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, Tailwind CSS |
| Backend | Python, FastAPI |
| LLM | Google Gemini |
| RAG Framework | LangChain |
| Embeddings | HuggingFace |
| Vector Database | Pinecone |
| Document Processing | PyPDF |
| Reranking | Cross-Encoder |

## Architecture

1. Load medical PDF documents.
2. Extract text and divide it into smaller chunks.
3. Generate vector embeddings using HuggingFace.
4. Store embeddings in Pinecone.
5. Retrieve relevant chunks using semantic similarity search.
6. Rerank retrieved documents using a Cross-Encoder.
7. Pass the relevant context to Google Gemini.
8. Return generated answers with source references.

## Project Structure

```text
MedRAG-AI/
├── backend/
│   ├── data/
│   ├── backend_server.py
│   ├── chatbot.py
│   ├── config.py
│   ├── data_processor.py
│   ├── llm_handler.py
│   ├── main.py
│   ├── rag_processor.py
│   └── vector_store.py
├── frontend/
│   ├── public/
│   ├── src/
│   └── package.json
├── src/
├── test/
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MedRAG-AI
```

### 2. Backend Setup

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the appropriate backend configuration directory.

Add the required API credentials:

```env
GEMINI_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

Never upload actual API keys or credentials.

### 4. Knowledge Base Setup

Place legally usable medical PDF documents inside:

```text
backend/data/
```

Run the document processing and indexing workflow according to the backend implementation.

### 5. Run the Backend

Use the backend entry point and startup instructions defined in the project.

### 6. Run the Frontend

```bash
cd frontend
npm install
npm start
```

## Future Improvements

- Improve retrieval accuracy and evaluation.
- Support additional document formats.
- Enhance conversation management.
- Add authentication and user-specific chat history.
- Improve hallucination detection.
- Enhance deployment and monitoring.

## Disclaimer

MedRAG-AI is intended for educational and informational purposes only. It does not provide medical diagnoses or replace professional medical advice. Always consult a qualified healthcare professional for medical concerns.

## Project

MedRAG-AI - Medical Knowledge Retrieval and AI-Powered Question Answering.
