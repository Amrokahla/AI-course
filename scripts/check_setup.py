from assistant.store import chunk_index, chunks, docs, questions

print(len(docs), "documents,", len(chunks), "chunks")
print("index:", chunk_index.shape)
print(len(questions), "questions")
