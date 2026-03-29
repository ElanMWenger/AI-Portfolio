from llama_index import SimpleDirectoryReader, VectorStoreIndex

documents = SimpleDirectoryReader('docs').load_data()

index = VectorStoreIndex.from_documents(documents)

query_engine = index.as_query_engine()

response = query_engine.query("What is an API?")

print(response)