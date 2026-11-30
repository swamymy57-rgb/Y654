from typing import Any, Optional
from pydantic import BaseModel, Field


class AIChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    user_id: Optional[str] = None
    context: Optional[dict[str, Any]] = None


class AIChatResponse(BaseModel):
    reply: str
    intent: str
    suggested_actions: list[str] = Field(default_factory=list)
    virtual_points_only: bool = True


class AIDiceChallengeRequest(BaseModel):
    bet_points: int = Field(default=10, ge=1, le=500)
    difficulty: str = Field(default="medium", pattern="^(easy|medium|hard)$")
    prediction: Optional[str] = Field(default=None, description="'higher', 'lower', or 'tie'")


class AIDiceChallengeResponse(BaseModel):
    player_dice: list[int]
    player_total: int
    bot_dice: list[int]
    bot_total: int
    winner: str
    virtual_points_delta: int
    bot_personality_quote: str
    explanation: str
    virtual_points_only: bool = True


class AIRecommendationResponse(BaseModel):
    recommended_games: list[dict[str, Any]]
    strategy_tip: str
    virtual_points_only: bool = True


class AIAnalysisRequest(BaseModel):
    game_id: str
    recent_scores: list[int] = Field(..., min_length=1, max_length=50)
    total_virtual_points: Optional[int] = 100


class AIAnalysisResponse(BaseModel):
    game_id: str
    skill_rating: str
    average_score: float
    win_rate_estimate: float
    coaching_tips: list[str]
    virtual_points_only: bool = True
