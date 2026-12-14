from pydantic import BaseModel, Field
from typing import List
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv("01_model/.env")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

class DayPlan(BaseModel):
    day: int
    morning: str
    afternoon: str
    evening: str

class TravelPlan(BaseModel):
    destination: str
    days: int
    budget: float

    itinerary: List[DayPlan] = Field(
        description="Detailed day-wise travel itinerary"
    )

structured_model = model.with_structured_output(TravelPlan)

response = structured_model.invoke(
    """
    Plan a detailed 5-day trip to Paris.
    Total budget is 1000 dollars.
    Include morning, afternoon and evening activities
    for every day.
    Keep the activities within the total budget.
    """
)

print(response.model_dump())