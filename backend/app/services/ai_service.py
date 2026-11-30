"""Y654 AI Intelligent Gaming Service.

Provides educational simulation intelligence, AI opponent bot,
strategy coaching, game recommendations, and AI chat assistance.
Virtual points only - strictly educational simulation.
"""

import os
import secrets
from typing import Any, Optional


class Y654AIEngine:
    """Core AI engine for Y654 platform."""

    BOT_QUOTES = {
        "win": [
            "Good game! The probabilities favored me this turn.",
            "Calculated move! Remember, dice variance balances over time.",
            "Victory for Y654 AI Bot! Care for a rematch?",
        ],
        "loss": [
            "Well played! Your roll beat my algorithmic odds!",
            "Impressive victory! Virtual points well earned.",
            "A well-deserved win for you. Let's roll again!",
        ],
        "tie": [
            "A statistical deadlock! Exactly identical totals.",
            "A perfect mirror match. Neither bot nor human yields!",
        ],
    }

    KNOWLEDGE_BASE = {
        "dice": {
            "title": "Dice Arena Simulation",
            "rules": "Two 6-sided dice are rolled. Totals range from 2 to 12. 7 is the most probable total with 16.67% chance (6/36 combinations).",
            "strategy": "Avoid high-risk bets on extreme numbers like 2 or 12 (2.78% probability each). Stick to virtual point ranges 6-8 for balanced variance.",
        },
        "virtual_points": {
            "title": "Virtual Points (VPOINT)",
            "rules": "Virtual points are purely educational tokens for in-game simulations. They carry zero monetary value and cannot be withdrawn or converted to fiat currency.",
            "strategy": "Manage your virtual bankroll with proper fractional unit sizing (never stake more than 5% per simulated round).",
        },
        "general": {
            "title": "Y654 Gaming Platform",
            "rules": "Y654 offers educational simulations and puzzle challenges designed for skill training and fair entertainment.",
            "strategy": "Play consistently, monitor score analytics, and enjoy safe interactive simulations.",
        },
    }

    @classmethod
    def chat_assist(
        cls,
        message: str,
        context: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:
        """Process conversational assistance for platform players."""
        lower_msg = message.lower().strip()

        # Optional Gemini integration if GEMINI_API_KEY is available
        api_key = os.environ.get("GEMINI_API_KEY")
        if api_key and len(lower_msg) > 10:
            try:
                from google import genai
                client = genai.Client(api_key=api_key)
                prompt = (
                    "You are Y654 AI, an intelligent educational gaming assistant for the Y654 virtual simulation platform. "
                    "Strict guidelines: virtual points only, no real-money gambling, safe educational tone. "
                    f"User query: {message}"
                )
                resp = client.models.generate_content(
                    model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
                    contents=prompt,
                )
                if resp and resp.text:
                    return {
                        "reply": resp.text.strip(),
                        "intent": "llm_response",
                        "suggested_actions": ["Roll in Dice Arena", "Check Virtual Balance", "View AI Recommendations"],
                        "virtual_points_only": True,
                    }
            except Exception:
                pass  # Fall back smoothly to built-in rule intelligence

        if any(w in lower_msg for w in ["dice", "roll", "probability", "odds"]):
            kb = cls.KNOWLEDGE_BASE["dice"]
            reply = f"{kb['title']}: {kb['rules']} AI Strategy Tip: {kb['strategy']}"
            intent = "dice_strategy"
            actions = ["Challenge AI in Dice", "Read Dice Rules", "View Available Games"]
        elif any(w in lower_msg for w in ["point", "vpoint", "wallet", "balance", "money", "withdraw", "cash"]):
            kb = cls.KNOWLEDGE_BASE["virtual_points"]
            reply = f"{kb['title']}: {kb['rules']} Management Tip: {kb['strategy']}"
            intent = "wallet_guidance"
            actions = ["Check Wallet Balance", "Daily Bonus Quest", "Game Lobby"]
        elif any(w in lower_msg for w in ["help", "hello", "hi", "guide", "who are you", "ai"]):
            reply = (
                "Welcome to Y654 AI! I am your intelligent companion for the Y654 Virtual Gaming Platform. "
                "I can assist you with virtual game mechanics, probabilistic strategy calculations, "
                "and interactive AI Bot challenges."
            )
            intent = "greeting"
            actions = ["Play Dice Challenge", "Get Game Recommendations", "Analyze My Performance"]
        else:
            reply = (
                "Y654 AI is ready to optimize your simulation experience! "
                "Ask me about virtual dice probabilities, game tactics, or challenge my AI Bot in a virtual dice showdown."
            )
            intent = "general_help"
            actions = ["Challenge Y654 AI Bot", "View Game Catalog"]

        return {
            "reply": reply,
            "intent": intent,
            "suggested_actions": actions,
            "virtual_points_only": True,
        }

    @classmethod
    def play_dice_challenge(
        cls,
        bet_points: int,
        difficulty: str = "medium",
        prediction: Optional[str] = None,
    ) -> dict[str, Any]:
        """Simulate a virtual dice roll contest between player and Y654 AI Bot."""
        if bet_points < 1:
            raise ValueError("Bet points must be greater than zero")
        if bet_points > 500:
            raise ValueError("Maximum virtual bet limit is 500 VPOINT")

        player_dice = [secrets.randbelow(6) + 1, secrets.randbelow(6) + 1]
        player_total = sum(player_dice)

        # Bot rolls with slight difficulty variance simulation
        bot_dice = [secrets.randbelow(6) + 1, secrets.randbelow(6) + 1]
        if difficulty == "hard" and sum(bot_dice) < 7 and secrets.randbelow(100) < 30:
            # Reroll lowest die once for competitive AI
            min_idx = 0 if bot_dice[0] < bot_dice[1] else 1
            bot_dice[min_idx] = secrets.randbelow(6) + 1

        bot_total = sum(bot_dice)

        if player_total > bot_total:
            winner = "player"
            points_delta = bet_points
            quote = secrets.choice(cls.BOT_QUOTES["loss"])
            explanation = f"Player total {player_total} beat Bot total {bot_total}. You earned {points_delta} virtual points!"
        elif bot_total > player_total:
            winner = "bot"
            points_delta = -bet_points
            quote = secrets.choice(cls.BOT_QUOTES["win"])
            explanation = f"Bot total {bot_total} exceeded Player total {player_total}. You lost {abs(points_delta)} virtual points."
        else:
            winner = "tie"
            points_delta = 0
            quote = secrets.choice(cls.BOT_QUOTES["tie"])
            explanation = f"Both rolled {player_total}! It's a draw, no virtual points lost."

        return {
            "player_dice": player_dice,
            "player_total": player_total,
            "bot_dice": bot_dice,
            "bot_total": bot_total,
            "winner": winner,
            "virtual_points_delta": points_delta,
            "bot_personality_quote": quote,
            "explanation": explanation,
            "virtual_points_only": True,
        }

    @classmethod
    def get_recommendations(cls, current_balance: int = 100) -> dict[str, Any]:
        """Generate personalized game recommendations."""
        recommendations = [
            {
                "game_id": "dice",
                "name": "Dice Arena",
                "category": "MINI_GAMES",
                "match_confidence": 0.95,
                "reason": "Fast paced, ideal for understanding probability and dice variance.",
            },
            {
                "game_id": "memory",
                "name": "Memory Match",
                "category": "PUZZLE_GAMES",
                "match_confidence": 0.88,
                "reason": "Cognitive endurance test with zero virtual points at risk.",
            },
            {
                "game_id": "number_guess",
                "name": "Number Challenge",
                "category": "MINI_GAMES",
                "match_confidence": 0.82,
                "reason": "Binary search exercise to test intuition and logic.",
            },
        ]

        if current_balance < 50:
            tip = "Your virtual balance is under 50 VPOINT. Play low-stake or puzzle simulations to build back points safely."
        else:
            tip = f"Healthy virtual balance of {current_balance} VPOINT. Consider testing strategies against the Y654 AI Bot!"

        return {
            "recommended_games": recommendations,
            "strategy_tip": tip,
            "virtual_points_only": True,
        }

    @classmethod
    def analyze_performance(
        cls,
        game_id: str,
        scores: list[int],
        total_virtual_points: int = 100,
    ) -> dict[str, Any]:
        """Educational performance coaching analysis."""
        if not scores:
            raise ValueError("Scores list cannot be empty")

        avg_score = round(sum(scores) / len(scores), 2)
        sorted_scores = sorted(scores)
        median = sorted_scores[len(sorted_scores) // 2]

        if avg_score >= 10:
            skill_rating = "Master"
            win_rate = 0.72
        elif avg_score >= 7:
            skill_rating = "Proficient"
            win_rate = 0.58
        elif avg_score >= 5:
            skill_rating = "Intermediate"
            win_rate = 0.45
        else:
            skill_rating = "Novice"
            win_rate = 0.30

        coaching_tips = [
            f"Your historical median roll/score is {median}.",
            "Track your session streaks to manage variance instead of chasing streaks.",
            "Maintain consistent stake sizing in virtual simulations for steady growth.",
        ]

        return {
            "game_id": game_id,
            "skill_rating": skill_rating,
            "average_score": avg_score,
            "win_rate_estimate": win_rate,
            "coaching_tips": coaching_tips,
            "virtual_points_only": True,
        }
