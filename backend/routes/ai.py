
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.ai_insights import generate_business_insights

router = APIRouter(
    prefix="/api",
    tags=["AI Insights"]
)

class AnalysisRequest(BaseModel):
    analysis: dict

@router.post("/ai-insights")
def create_ai_insights(request: AnalysisRequest):

    try:
        insights = generate_business_insights(
            request.analysis
        )

        return {
            "status": "success",
            "insights": insights
        }

    except ValueError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
