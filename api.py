from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

app = FastAPI()

# Load dataset
df = pd.read_csv("titanic.csv")

class Question(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "Titanic Smart API Running"}

@app.post("/chat")
def chat(q: Question):
    question = q.question.lower()

    # Total passengers
    if "how many passengers" in question:
        return {"answer": f"Total passengers: {len(df)}"}

    # Survived
    if "survived" in question:
        return {"answer": f"Survived passengers: {df['Survived'].sum()}"}

    # Average age
    if "average age" in question:
        return {"answer": f"Average age: {round(df['Age'].mean(), 2)}"}

    # Count males
    if "male" in question:
        return {"answer": f"Total males: {len(df[df['Sex']=='male'])}"}

    # Count females
    if "female" in question:
        return {"answer": f"Total females: {len(df[df['Sex']=='female'])}"}

    # 1st class
    if "1st class" in question or "first class" in question:
        return {"answer": f"Passengers in 1st class: {len(df[df['Pclass']==1])}"}

    # Oldest passenger
    if "oldest" in question:
        oldest = df['Age'].max()
        return {"answer": f"Oldest passenger age: {oldest}"}

    return {"answer": "Sorry, I don't understand that question yet."}