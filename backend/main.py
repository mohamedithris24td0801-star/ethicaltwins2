from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import random
import numpy as np
from faker import Faker
from models import PatientInput, SyntheticTwin, DrugTrialInput, DrugTrialResult
from twin_generator import TwinGenerator
from drug_simulator import DrugSimulator

app = FastAPI(
    title="Ethical Twins API",
    description="AI-powered synthetic patient twin generation for healthcare research",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
twin_generator = TwinGenerator()
drug_simulator = DrugSimulator()

@app.get("/")
async def root():
    return {"message": "Ethical Twins API - Healthcare AI Solution"}

@app.post("/generate-twins", response_model=List[SyntheticTwin])
async def generate_twins(patient_input: PatientInput):
    """Generate 5 synthetic patient twins based on input demographics"""
    try:
        twins = twin_generator.generate_twins(patient_input)
        return twins
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating twins: {str(e)}")

@app.post("/simulate-drug-trial", response_model=DrugTrialResult)
async def simulate_drug_trial(trial_input: DrugTrialInput):
    """Simulate drug safety testing across synthetic twins"""
    try:
        result = drug_simulator.simulate_trial(trial_input)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error simulating trial: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)