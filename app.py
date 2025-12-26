from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class InputData(BaseModel):
    age: int
    income: int

@app.get("/")   # 👈 ADD THIS
def root():
    return {"message": "Backend is running successfully"}

@app.post("/predict")
def predict(data: InputData):
    if data.age >= 18 and data.income > 30000:
        result = "Eligible"
    else:
        result = "Not Eligible"

    return {"result": result}
