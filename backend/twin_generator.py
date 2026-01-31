import random
import uuid
from typing import List, Dict
from faker import Faker
import numpy as np
from models import PatientInput, SyntheticTwin, BloodGroup

class TwinGenerator:
    def __init__(self):
        self.fake = Faker()
        self.ethnicity_health_profiles = {
            "European": {"cardiovascular_risk": "low", "diabetes_risk": "medium"},
            "Asian": {"cardiovascular_risk": "medium", "diabetes_risk": "high"},
            "African": {"cardiovascular_risk": "high", "diabetes_risk": "medium"},
            "Hispanic": {"cardiovascular_risk": "medium", "diabetes_risk": "high"},
            "Middle Eastern": {"cardiovascular_risk": "medium", "diabetes_risk": "medium"},
        }
    
    def generate_twins(self, patient_input: PatientInput) -> List[SyntheticTwin]:
        """Generate 5 diverse synthetic twins based on input patient data"""
        twins = []
        base_ethnicity = self._map_country_to_ethnicity(patient_input.country)
        
        for i in range(5):
            twin = self._create_synthetic_twin(patient_input, i, base_ethnicity)
            twins.append(twin)
        
        return twins
    
    def _create_synthetic_twin(self, input_data: PatientInput, twin_index: int, base_ethnicity: str) -> SyntheticTwin:
        """Create a single synthetic twin with biological variations"""
        
        # Generate variations while maintaining biological accuracy
        age_variation = random.randint(-5, 5)
        age = max(1, min(120, input_data.age + age_variation))
        
        height_variation = random.uniform(-10, 10)
        height = max(50, min(250, input_data.height + height_variation))
        
        weight_variation = random.uniform(-15, 15)
        weight = max(20, min(300, input_data.weight + weight_variation))
        
        bmi = weight / ((height / 100) ** 2)
        
        # Vary ethnicity for diversity
        ethnicities = ["European", "Asian", "African", "Hispanic", "Middle Eastern"]
        if twin_index == 0:
            ethnicity = base_ethnicity
        else:
            ethnicity = random.choice(ethnicities)
        
        # Generate biological markers
        biological_markers = self._generate_biological_markers(ethnicity, age, bmi)
        biological_markers.update(input_data.biological_markers or {})
        
        # Generate health profile
        health_profile = self._generate_health_profile(ethnicity, age, bmi)
        
        # Calculate match accuracy (higher for first twin, varied for others)
        if twin_index == 0:
            match_accuracy = random.uniform(0.85, 0.95)
        else:
            match_accuracy = random.uniform(0.70, 0.90)
        
        return SyntheticTwin(
            twin_id=str(uuid.uuid4()),
            name=self.fake.name(),
            age=age,
            height=round(height, 1),
            weight=round(weight, 1),
            bmi=round(bmi, 2),
            blood_group=self._vary_blood_group(input_data.blood_group, twin_index),
            ethnicity=ethnicity,
            biological_markers=biological_markers,
            match_accuracy=round(match_accuracy, 3),
            health_profile=health_profile
        )
    
    def _map_country_to_ethnicity(self, country: str) -> str:
        """Map country to general ethnicity for health profiling"""
        country_lower = country.lower()
        
        if any(region in country_lower for region in ["europe", "german", "french", "british", "italian", "spanish"]):
            return "European"
        elif any(region in country_lower for region in ["china", "japan", "korea", "asian", "india", "thailand"]):
            return "Asian"
        elif any(region in country_lower for region in ["africa", "nigeria", "kenya", "south africa"]):
            return "African"
        elif any(region in country_lower for region in ["mexico", "brazil", "hispanic", "latino", "argentina"]):
            return "Hispanic"
        elif any(region in country_lower for region in ["middle east", "arab", "iran", "turkey"]):
            return "Middle Eastern"
        else:
            return "European"  # Default
    
    def _vary_blood_group(self, original_blood_group: BloodGroup, twin_index: int) -> BloodGroup:
        """Vary blood group for diversity while maintaining some similarity"""
        if twin_index == 0:
            return original_blood_group
        
        # 70% chance to keep same blood group, 30% to vary
        if random.random() < 0.7:
            return original_blood_group
        else:
            return random.choice(list(BloodGroup))
    
    def _generate_biological_markers(self, ethnicity: str, age: int, bmi: float) -> Dict[str, str]:
        """Generate realistic biological markers based on demographics"""
        markers = {}
        
        # Blood pressure (varies by ethnicity and age)
        if ethnicity == "African":
            systolic = random.randint(125, 145)
        else:
            systolic = random.randint(110, 135)
        
        if age > 50:
            systolic += random.randint(5, 15)
        
        diastolic = random.randint(70, 90)
        markers["blood_pressure"] = f"{systolic}/{diastolic}"
        
        # Cholesterol levels
        if bmi > 25:
            cholesterol = random.randint(200, 250)
        else:
            cholesterol = random.randint(150, 200)
        markers["cholesterol"] = f"{cholesterol} mg/dL"
        
        # Blood sugar
        if ethnicity in ["Asian", "Hispanic"]:
            blood_sugar = random.randint(90, 110)
        else:
            blood_sugar = random.randint(80, 100)
        markers["blood_sugar"] = f"{blood_sugar} mg/dL"
        
        # Heart rate
        heart_rate = random.randint(60, 100)
        markers["heart_rate"] = f"{heart_rate} bpm"
        
        return markers
    
    def _generate_health_profile(self, ethnicity: str, age: int, bmi: float) -> Dict[str, str]:
        """Generate health profile based on demographic factors"""
        profile = {}
        
        # Get base risk factors for ethnicity
        base_profile = self.ethnicity_health_profiles.get(ethnicity, {})
        profile.update(base_profile)
        
        # Age-based adjustments
        if age > 65:
            profile["age_related_risk"] = "high"
        elif age > 45:
            profile["age_related_risk"] = "medium"
        else:
            profile["age_related_risk"] = "low"
        
        # BMI-based adjustments
        if bmi > 30:
            profile["obesity_risk"] = "high"
        elif bmi > 25:
            profile["obesity_risk"] = "medium"
        else:
            profile["obesity_risk"] = "low"
        
        # Overall health status
        risk_factors = [v for v in profile.values() if v == "high"]
        if len(risk_factors) >= 2:
            profile["overall_health"] = "requires_monitoring"
        elif len(risk_factors) == 1:
            profile["overall_health"] = "moderate_risk"
        else:
            profile["overall_health"] = "healthy"
        
        return profile