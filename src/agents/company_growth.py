from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
import os
from .prompts.system_promts import fundamentals_analysis_prompt

load_dotenv()
'''GROQ_API_KEY=os.getenv('GROQ_API_KEY')
TAVILY_API_KEY=os.getenv('TAVILY_API_KEY')'''

@tool
def search(user_query: str) -> str:
    """Search for information."""
    return f"Results for: {user_query}"

def company_analysis(user_query: str) -> str:
    
    """
    args : user_query: A string containing the company name or ticker symbol
        Company Growth :

        Analyze revenue growth trends and consistency.
        Calculate 3-year and 5-year CAGR.
        Determine whether growth is accelerating or slowing.
        Identify key business segments driving growth.
        Assess whether growth is organic or acquisition-driven.
        returns: A string containing the company's growth analysis in Markdown format with 5 bullet points.

        
    """
    company_analysis_agent = create_agent(
        "groq:qwen/qwen3-32b",
        tools=[search], 
        system_prompt=fundamentals_analysis_prompt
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



