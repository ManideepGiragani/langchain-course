from dotenv import load_dotenv

#import os 

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
#from  tavily import TavilyClient
from langchain_tavily import TavilySearch


#tavily = TavilyClient()

""" @tool
def search(query: str) -> str:
    
    tool that searches over internet
    Args:   
        query: The query to search for 
    Returns: 
        The search result
    
    print(f"Searching for {query}")
    return tavily.search(query=query)
 """
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
#llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")
tools = [TavilySearch()]
agent = create_agent(model= llm, tools=tools)


def main():
    print("Hello from search-agent!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 internship or working student posting in linkedin for an electrical Master's student with AAS, Agentic AI and PLC Programming skills in the European Union and list their details")})
    print(result)


if __name__ == "__main__":
    main()
