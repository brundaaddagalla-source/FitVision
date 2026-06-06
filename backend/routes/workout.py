from fastapi import APIRouter
from schemas.user_schema import UserProfile
from services.gemini_service import generate_workout
from utils.bmi import calculate_bmi
import json
from database.mongodb import db
from utils.calories import calculate_calories


router = APIRouter()

@router.post("/generate-workout")
async def workout(data: UserProfile):

    bmi = calculate_bmi(
        data.weight,
        data.height
    )
    calories = calculate_calories(
    data.weight,
    data.height,
    data.age
    )

    user_data = {
            "name": data.name,
            "age": data.age,
            "gender": data.gender,
            "height": data.height,
            "weight": data.weight,
            "goal": data.goal,
            "activity_level": data.activity_level,
            "workout_location": data.workout_location,
            "bmi": bmi
        }
    print(db.name)
    print(db)
    db.users.update_one(
    {"name": data.name},
    {"$set": user_data},
    upsert=True
)

    prompt = f"""
    Create a detailed 6-day workout plan.

    User:
    Age: {data.age}
    Gender: {data.gender}
    Weight: {data.weight}
    Height: {data.height}
    Goal: {data.goal}
    Activity Level: {data.activity_level}
    Workout Location: {data.workout_location}

    Return ONLY valid JSON.

    {{
    "timeline":"4 months",
    "workout_plan":[
        {{
        "day":"Monday",
        "focus":"Full Body Strength",
        "exercises":[
            {{
            "name":"Squats",
            "sets":3,
            "reps":"12"
            }},
            {{
            "name":"Push Ups",
            "sets":3,
            "reps":"15"
            }},
            {{
            "name":"Plank",
            "sets":3,
            "reps":"45 sec"
            }}
        ]
        }}
    ]
    }}

    Rules:
    1. Return only JSON.
    2. No markdown.
    3. No explanation.
    4. Every day must contain exercises array.
    5. Generate all 6 days.
    """


    result = generate_workout(prompt)

    if result is None:
        return {
            "status": "error",
            "message": "Gemini unavailable"
        }

    try:
        workout_data = json.loads(result)

        workout_data["bmi"] = bmi
        workout_data["calories"] = calories

        return workout_data

    except Exception as e:
        print("JSON Parse Error:", e)

        return {
            "bmi": bmi,
            "calories": calories,
            "timeline": "4 months",
            "workout_plan": []
        }