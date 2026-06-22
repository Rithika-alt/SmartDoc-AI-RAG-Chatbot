from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini"
)


def ask(question,docs):

    response=llm.invoke(
        f"""
        Answer using context:

        {docs}

        Question:
        {question}
        """
    )

    return response.content