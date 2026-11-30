"""Y654 AI API Routes."""

from fastapi import APIRouter, HTTPException, status

from app.schemas.ai import (
    AIChatRequest,
    AIChatResponse,
    AIDiceChallengeRequest,
    AIDiceChallengeResponse,
    AIRecommendationResponse,
    AIAnalysisRequest,
    AIAnalysisResponse,
)
from app.services.ai_service import Y654AIEngine

router = APIRouter(prefix="/ai", tags=["Y654 AI"])


@router.get("/status")
async def ai_status():
    """Check Y654 AI system health and capabilities."""
    return {
        "service": "Y654 AI Intelligence Engine",
        "version": "1.0.0",
        "status": "online",
        "features": [
            "conversational_assistant",
            "ai_bot_dice_challenge",
            "game_recommendations",
            "performance_analytics",
        ],
        "virtual_points_only": True,
    }


@router.post("/chat", response_model=AIChatResponse)
async def chat_with_ai(payload: AIChatRequest):
    """Interact with the Y654 AI gaming assistant."""
    try:
        res = Y654AIEngine.chat_assist(payload.message, payload.context)
        return AIChatResponse(**res)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"AI Assistant error: {str(exc)}",
        )


@router.post("/dice-challenge", response_model=AIDiceChallengeResponse)
async def ai_dice_challenge(payload: AIDiceChallengeRequest):
    """Challenge the Y654 AI Bot in an educational virtual dice roll."""
    try:
        res = Y654AIEngine.play_dice_challenge(
            bet_points=payload.bet_points,
            difficulty=payload.difficulty,
            prediction=payload.prediction,
        )
        return AIDiceChallengeResponse(**res)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )


@router.get("/recommendations", response_model=AIRecommendationResponse)
async def get_ai_recommendations(balance: int = 100):
    """Get AI-driven game suggestions and strategy tips."""
    res = Y654AIEngine.get_recommendations(current_balance=balance)
    return AIRecommendationResponse(**res)


@router.post("/analyze-performance", response_model=AIAnalysisResponse)
async def analyze_player_performance(payload: AIAnalysisRequest):
    """Analyze gameplay statistics and provide coaching insights."""
    try:
        res = Y654AIEngine.analyze_performance(
            game_id=payload.game_id,
            scores=payload.recent_scores,
            total_virtual_points=payload.total_virtual_points or 100,
        )
        return AIAnalysisResponse(**res)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )
