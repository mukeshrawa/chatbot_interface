import uuid
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_chroma import Chroma
from embedding import create_embeddings, create_question_embedding

# Create ChromaDB storage
vector_store = Chroma(
    collection_name="pdf_documents",
    persist_directory="./chroma_db"
)

def split_pdf_pages(pages, fileName):

    # Configure the chunking process
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    # Convert extracted PDF pages into LangChain Documents
    documents = []

    for page in pages:

        document = Document(
            page_content=page["text"],
            metadata={
                "filename": fileName,
                "page": page["page"]
            }
        )

        documents.append(document)

    # Split documents into smaller chunks
    chunks = text_splitter.split_documents(documents)
    return chunks


# Save PDF chunks
def save_chunks(chunks):
    texts = [chunk.page_content for chunk in chunks]
    metadata = [chunk.metadata for chunk in chunks]

    #create embeddings using NVIDIA_EMBEDDING_MODEL
    embeddings = create_embeddings(texts)

     # Generate unique IDs for chunks
    ids = [str(uuid.uuid4()) for _ in chunks]

    print("Saving data to ChromaDB...")

    vector_store._collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadata
    )

    print("Data saved successfully")

    return len(chunks)

def search_chunks(question, top=5):

    # Generate embedding for user's question
    question_embedding = create_question_embedding(question)

    # Search ChromaDB
    results = vector_store._collection.query(
        query_embeddings=[question_embedding],
        n_results=top,
        include=["documents", "metadatas", "distances"]
    )

    return results