from openai import OpenAI
from config import NVIDIA_EMBEDDING_MODEL, Nvidia_API_KEY


# Create NVIDIA API client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=Nvidia_API_KEY
)

# Create embeddings for PDF text
def create_embeddings(text_list):
    # For RAG, set input_type to "passage" for documents and "query" for search queries
    response = client.embeddings.create(
        input=text_list,
        model=NVIDIA_EMBEDDING_MODEL,
        encoding_format="float",
        extra_body={"modality": "text", "input_type": "passage", "truncate": "END"}
        )

    return [item.embedding for item in response.data]

# Create embedding for user's question
def create_question_embedding(question):

    response = client.embeddings.create(
        model=NVIDIA_EMBEDDING_MODEL,
        input=question,
        extra_body={
            "input_type": "query"
        }
    )
    return response.data[0].embedding


