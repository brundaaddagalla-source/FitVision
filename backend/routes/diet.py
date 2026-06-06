from fastapi import APIRouter
from schemas.user_schema import UserProfile
from services.gemini_service import generate_workout
import json

router = APIRouter()

@router.post("/generate-diet")
async def generate_diet(data: UserProfile):

    prompt = f"""
    Create a diet plan for:

    Goal: {data.goal}
    Weight: {data.weight}

    Return ONLY JSON in this format:

    {{
      "target_calories": 2200,
      "protein": 140,
      "carbs": 220,
      "fats": 60,
      "diet_plan": [
        {{
          "meal": "Breakfast",
          "items": ["Oats", "Milk", "Banana"]
        }},
        {{
          "meal": "Lunch",
          "items": ["Rice", "Chicken", "Vegetables"]
        }},
        {{
          "meal": "Snacks",
          "items": ["Almonds", "Apple"]
        }},
        {{
          "meal": "Dinner",
          "items": ["Roti", "Paneer", "Salad"]
        }}
      ]
    }}
    """

    try:
        result = generate_workout(prompt)

        if result is None:
            raise Exception("Gemini unavailable")

        return json.loads(result)

    except Exception as e:
        print("DIET ERROR:", e)

        return {
            "target_calories": 2200,
            "protein": 140,
            "carbs": 220,
            "fats": 60,
            "diet_plan": [
                {
                    "meal": "Breakfast",
                    "items": ["Oats", "Milk", "Banana"]
                },
                {
                    "meal": "Lunch",
                    "items": ["Rice", "Chicken", "Vegetables"]
                },
                {
                    "meal": "Snacks",
                    "items": ["Almonds", "Apple"]
                },
                {
                    "meal": "Dinner",
                    "items": ["Roti", "Paneer", "Salad"]
                }
            ]
        }