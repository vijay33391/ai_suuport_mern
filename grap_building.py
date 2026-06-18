from dotenv import load_dotenv
load_dotenv()

# stock 
from src.agents.prompts.system_promts import fundamentals_analysis_prompt, company_analysis_prompt
from src.agents import company_analysis,company_growth,risk_analysis
# cryto
from src.agents.prompts.system_promts import cryto_analysis_prompt
from src.agents.cryto_analysis import cryto_analyser

from langchain.messages import AnyMessage
from typing_extensions import Annotated, TypedDict
import operator

class MessageState(TypedDict):
    messages: Annotated[list[AnyMessage],operator.add]
    query:str 
    next=str
    cur_reasing=str
    
class Route(TypedDict):
    route: Annotated[str,operator.add]
    
    
# supervied agent for route the query to the right agent based on the user query and the system prompt.

