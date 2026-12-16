from rag import search_chunks

# Ask a question about your uploaded PDF
results = search_chunks("from where the word “educate” comes from")

# print(results)

# Print matching PDF content

docs = results["documents"][0]
metas = results["metadatas"][0] or [{}] * len(docs)
dists = results["distances"][0]

print(docs)
print(metas)
print(dists)
