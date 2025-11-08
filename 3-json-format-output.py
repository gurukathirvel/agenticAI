from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import argparse
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()  # take environment variables from .env.

class LearningOutline(BaseModel):
    topic_title: str = Field(..., description="The title of the learning topic")
    content_outline: list[str] = Field(..., description="A list of buller points outlining the cnntent")

parser = PydanticOutputParser(pydantic_object=LearningOutline)
format_instructions = parser.get_format_instructions()

llm_gemini = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

args = argparse.ArgumentParser(description="Generate learning outline using Gemini LLM")
args.add_argument("--topic",type=str, required=True,help="Topic for the learning")
args.add_argument("--audience",type=str, required=True,help="Target audience for the learning")
parsed_args = args.parse_args()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Prompt Templates"),
        ("human", """{topic} for {audience},"
        Respond in JSON format following these instruction:
         {format_instructions}
         Do not include any commentary or markdown fences,
         Adhere to JSON schema and field descriptions strictly."""),

    ]
)


chain = prompt | llm_gemini # creat a chain by piping prompt to llm

variables = {
    "topic": parsed_args.topic,
    "audience": parsed_args.audience,
    "format_instructions": format_instructions
}

response = chain.invoke(variables)

print("Response from Gemini Model:")
print("Response Content:")
print(response.content)

###>python 3-json-format-output.py --topic "Agentic AI" --audience "Aspiring AI Professionals"