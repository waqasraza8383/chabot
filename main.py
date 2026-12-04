from langchain_core.messages import HumanMessage,AIMessage,SystemMessage,BaseMessage
from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated,List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langgraph.graph import StateGraph
from pydantic import BaseModel
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
# from langchain_community.document_loaders import PyPDFLoader
from pydantic import BaseModel
from langgraph.checkpoint.memory import MemorySaver
# from langchain_community.vectorstores import FAISS
load_dotenv()



llm=ChatGroq(model="openai/gpt-oss-20b")
from langgraph.graph.message import add_messages
class ChatState(TypedDict):
    messages:Annotated[List[BaseMessage],add_messages]

def chat_node(state:ChatState):
    messages=state['messages']
    response=llm.invoke(messages)
    return{'messages':[response]}

checkpointer=MemorySaver()
graph=StateGraph(ChatState)
graph.add_node('chat_node',chat_node)
graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)
chatbot=graph.compile(checkpointer=checkpointer)











# thread_id='1'
# while True:
#     user_input = input("User: ")
#     if user_input.lower() == "exit" or user_input.lower() == "quit" or user_input.lower() == "q":
#         break
#     else:
#         config={'configurable':{'thread_id':thread_id}}
#         response = chat_bot.invoke({"messages": [HumanMessage(content=user_input)]}, config=config)
#         print(response["messages"][-1].content)
