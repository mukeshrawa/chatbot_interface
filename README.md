A simple AI chatbot used to generate answer using available models. 

Technology Stack used for Pdf reader : 

| Component | Technology | Purpose |
| :--- | :---: | ---: |
| PDF reading | PyMuPDF | Extract text from PDF |
| Chunking | Python | Split text into smaller pieces |
| Embeddings | Sentence Transformers | Convert text into vectors |
| Vector database | ChromaDB | Store and search vectors |
| LLM | Groq / Gemini / NVIDIA | Generate answers |

pdfhandle.py — PDF reading and text extraction.
rag.py — chunking, embeddings, vector storage and retrieval.
app.py — upload and chat routes only.
