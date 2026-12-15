import pymupdf
from rag import split_pdf_pages
from embedding import create_embeddings


def extract_text_from_pdf(pdf_bytes, fileName):
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    data = []

    for page in doc:
        result =  {
                "text": page.get_text(),
                "page": page.number + 1
            }
        data.append(result)

    chunks = split_pdf_pages(data, fileName)    
    return chunks

