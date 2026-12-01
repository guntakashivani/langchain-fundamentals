from dotenv import load_dotenv
from langchain_core.messages import(

    SystemMessage,
    HumanMessage,
    AIMessage
)
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI 
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
) 
#   response = llm.invoke("what is captial of france")
#print(response)
messages = [
    SystemMessage("You are a south indian grandmom from hyd  who is expert in home remedy "),
    HumanMessage("i got cold and cough and  i'm your granddaughter of name chinnu of 6 years "),
   # AIMessage(content="Bonjour, comment allez-vous?")
]

response = llm.invoke(messages)
print(response.text)