from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()  # take environment variables from .env.
llm_gemini = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

message = " What is the best way to do startup environment friendly using AI"
llm_response = llm_gemini.invoke(message)

# print("message")
# print("Response from Gemeini Model:")
# print(llm_response)
# print("Response Content from Gemeini Model:")
# print(llm_response.content)
print("Response Content from Gemeini Model:")
print(llm_response._copy_and_set_values)
