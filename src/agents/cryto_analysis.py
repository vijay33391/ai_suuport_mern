from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
import os
from .prompts.system_promts import cryto_analysis_prompt

load_dotenv()
'''GROQ_API_KEY=os.getenv('GROQ_API_KEY')
TAVILY_API_KEY=os.getenv('TAVILY_API_KEY') '''
@tool
def search(user_query: str) -> str:
    """Search for information."""
    return f"Results for: {user_query}"

def cryto_analyser(user_query: str) -> str:
    
    """
    your are only capaability for analyse and answer only the cryto realted  question:
    
    """
    

    company_analysis_agent = create_agent(
        "groq:qwen/qwen3-32b",
        tools=[search], 
        system_prompt=cryto_analysis_prompt
    )
    result = company_analysis_agent.invoke({
        "messages": [{"role": "user", "content": [{"type": "text", "text": user_query}]}]
    })
    
    # Extract only the content of the last AI response message
    if isinstance(result, dict) and "messages" in result:
        messages = result["messages"]
        if messages:
            last_message = messages[-1]
            if hasattr(last_message, "content"):
                return last_message.content
            elif isinstance(last_message, dict) and "content" in last_message:
                return last_message["content"]
                
    return str(result)



