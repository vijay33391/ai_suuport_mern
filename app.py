import sys
import os
from dotenv import load_dotenv
load_dotenv()

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.prompts.system_promts import fundamentals_analysis_prompt,company_analysis_prompt
from src.agents import company_analysis,company_growth

# cryto
from src.agents.prompts.system_promts import cryto_analysis_prompt
from src.agents.cryto_analysis import cryto_analyser


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agents.cryto_analysis import cryto_analyser

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.agents.cryto_analysis import cryto_analyser

app = FastAPI()
class AnalyzeRequest(BaseModel):
    query: str


@app.post("/cryto_analyze")
def analyze(request: AnalyzeRequest):
    try:
        result = cryto_analyser(request.query)

        return {
            "status": "success",
            "query": request.query,
            "result": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


if __name__ == "__main__":
    uvicorn.run(
        "app:app",      # filename:app_instance
        host="0.0.0.0",
        port=8000,
        reload=True
    )