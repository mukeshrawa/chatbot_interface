from embedding import create_embeddings

texts = [
    "Python is a programming language.",
    "Machine learning is a branch of AI."
]

vectors = create_embeddings(texts)

print("Total embeddings:", len(vectors))
