from rag import search_chunks

# Ask a question about your uploaded PDF
results = search_chunks("What is education?")

print(results)

# Print matching PDF content
# for result in results:

#     print("Text:", result["text"])

#     print("Page:", result["metadata"]["page"])

#     print("-------------------")