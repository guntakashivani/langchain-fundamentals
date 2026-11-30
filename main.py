from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI 

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    ) 

response = llm.invoke("what is captial of france")

print(response)