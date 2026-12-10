
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def split_pdf_pages(pages, fileName):

    # Configure the chunking process
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20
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
