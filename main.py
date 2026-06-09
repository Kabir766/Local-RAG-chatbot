from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
your are a expert in answereing questions about pizza restaurant 

Here are some relvant reviews {reviews}

Here is a question about the restaurant {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("\n\n--------------------------------")
    question = input("Ask a question about the restaurant (q to quit): ")
    print("--------------------------------\n\n")
    if question == "q":
        break

    reviews = retriever.invoke(question)

    result = chain.invoke({"reviews" : reviews, "question": question})
    print(result)