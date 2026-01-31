from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from enum import Enum

class BloodGroup(str, Enum):
    A_POSITIVE = "A+"
    A_NEGATIVE = "A-"
    B_POSITIVE = "B+"
    B_NEGATIVE = "B-"
    AB_POSITIVE = "AB+"
    AB_NEGATIVE = "AB-"
    O_POSITIVE = "O+"
    O_NEGATIVE = "O-"

class PatientInput(BaseModel):
    age: int = Field(..., ge=1, le=120, description="Patient age")
    name: str = Field(..., min_length=1, description="Patient name")
    height: float = Field(..., ge=50, le=250, description="Height in cm")
    weight: float = Field(..., ge=20, le=300, description="Weight in kg")
    blood_group: BloodGroup = Field(..., description="Blood group")
    country: str = Field(..., min_length=1, description="Country/Ethnicity")
    biological_markers: Optional[Dict[str, str]] = Field(default={}, description="Additional biological markers")
    medicine_name: str = Field(..., min_length=1, description="Medicine to be tested")

class SyntheticTwin(BaseModel):
    twin_id: str
    name: str
    age: int
    height: float
    weight: float
    bmi: float
    blood_group: BloodGroup
    ethnicity: str
    biological_markers: Dict[str, str]
    match_accuracy: float = Field(..., ge=0.0, le=1.0, description="Match accuracy score")
    health_profile: Dict[str, str]

class DrugTrialInput(BaseModel):
    medicine_name: str
    twins: List[SyntheticTwin]
    trial_duration_days: Optional[int] = Field(default=30, description="Trial duration in days")

class TrialResult(BaseModel):
    twin_id: str
    twin_name: str
    safety_score: float = Field(..., ge=0.0, le=1.0)
    risk_level: str  # "Low", "Medium", "High"
    side_effects: List[str]
    efficacy_score: float = Field(..., ge=0.0, le=1.0)
    demographic_group: str

class DrugTrialResult(BaseModel):
    medicine_name: str
    overall_safety_rating: str
    success_rate: float
    trial_results: List[TrialResult]
    demographic_analysis: Dict[str, Dict[str, float]]
    recommendations: List[str]