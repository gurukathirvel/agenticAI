from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import argparse

load_dotenv()  # take environment variables from .env.
llm_gemini = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
args = argparse.ArgumentParser(description="Generate learning outline using Gemini LLM")
args.add_argument("--topic",type=str, required=True,help="Topic for the learning")
args.add_argument("--audience",type=str, required=True,help="Target audience for the learning")
parsed_args = args.parse_args()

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
    "topic": parsed_args.topic,
    "audience": parsed_args.audience
}

response = chain.invoke(variables)

print("Response from Gemini Model:")
print("Response Content:")
print(response.content)