from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()  # take environment variables from .env.
llm_gemini = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Prompt Templates"),
        ("human", """{topic} for {audience},"
        Respond with format of:
        Topic Title: <Title>
        Content Outline: <list of bullet points>"""),

    ]
)


chain = prompt | llm_gemini # creat a chain by piping prompt to llm

variables = {
    "topic": "Agentic AI",
    "audience": "Aspiring AI Professionals"
}

response = chain.invoke(variables)

print("Response from Gemini Model:")
print("Response Content:")
print(response.content)