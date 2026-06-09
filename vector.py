from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

#csv file location
df = pd.read_csv("realistic_restaurant_reviews.csv")
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)

if add_documents:
    documents = []
    ids = []
     
     #for each row in the csv file, create a document and add it to the list of documents
for i, row in df.iterrows():
        doc = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={"rating": row["Rating"], "date": row["Date"]},
        )
        ids.append(str(i))
        documents.append(doc)

    #create a chroma vector store and add the documents to it

vector_store = Chroma(
    collection_name="restaurant_reviews",
    embedding_function=embeddings,
    persist_directory=db_location
    )
if add_documents:
    vector_store.add_documents(documents, ids=ids)

#set up the retriever to retrieve the top 5 most similar documents to a query

retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)