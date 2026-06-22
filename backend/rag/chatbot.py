import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.2
)



def answer_question(db, question):


    docs = db.similarity_search(
        question,
        k=3
    )


    context = ""

    for doc in docs:
        context += doc.page_content + "\n"



    prompt = f"""

You are SmartDoc AI.

Answer only using this document.

Document:

{context}


Question:

{question}

"""


    response = llm.invoke(prompt)


    return response.content