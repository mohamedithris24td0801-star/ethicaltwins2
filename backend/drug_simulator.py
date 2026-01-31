import random
from typing import List, Dict
from models import DrugTrialInput, DrugTrialResult, TrialResult, SyntheticTwin

class DrugSimulator:
    def __init__(self):
        self.drug_side_effects = {
            "cardiovascular": ["dizziness", "palpitations", "chest pain", "fatigue"],
            "gastrointestinal": ["nausea", "vomiting", "diarrhea", "stomach pain"],
            "neurological": ["headache", "drowsiness", "confusion", "tremors"],
            "dermatological": ["rash", "itching", "swelling", "hives"],
            "respiratory": ["shortness of breath", "cough", "wheezing"]
        }
        
        self.ethnicity_drug_responses = {
            "European": {"metabolism": "normal", "sensitivity": 1.0},
            "Asian": {"metabolism": "slow", "sensitivity": 1.3},
            "African": {"metabolism": "fast", "sensitivity": 0.8},
            "Hispanic": {"metabolism": "normal", "sensitivity": 1.1},
            "Middle Eastern": {"metabolism": "normal", "sensitivity": 1.0}
        }
    
    def simulate_trial(self, trial_input: DrugTrialInput) -> DrugTrialResult:
        """Simulate drug trial across all synthetic twins"""
        
        trial_results = []
        demographic_groups = {}
        
        for twin in trial_input.twins:
            result = self._simulate_individual_response(twin, trial_input.medicine_name)
            trial_results.append(result)
            
            # Group by demographic
            demo_key = f"{twin.ethnicity}_{self._get_age_group(twin.age)}"
            if demo_key not in demographic_groups:
                demographic_groups[demo_key] = {"safety_scores": [], "efficacy_scores": []}
            
            demographic_groups[demo_key]["safety_scores"].append(result.safety_score)
            demographic_groups[demo_key]["efficacy_scores"].append(result.efficacy_score)
        
        # Calculate overall metrics
        overall_safety = sum(r.safety_score for r in trial_results) / len(trial_results)
        success_rate = len([r for r in trial_results if r.safety_score >= 0.7]) / len(trial_results)
        
        # Determine overall safety rating
        if overall_safety >= 0.8:
            safety_rating = "Safe"
        elif overall_safety >= 0.6:
            safety_rating = "Moderate Risk"
        else:
            safety_rating = "High Risk"
        
        # Generate demographic analysis
        demographic_analysis = {}
        for demo_key, scores in demographic_groups.items():
            demographic_analysis[demo_key] = {
                "avg_safety": sum(scores["safety_scores"]) / len(scores["safety_scores"]),
                "avg_efficacy": sum(scores["efficacy_scores"]) / len(scores["efficacy_scores"]),
                "sample_size": len(scores["safety_scores"])
            }
        
        # Generate recommendations
        recommendations = self._generate_recommendations(trial_results, demographic_analysis)
        
        return DrugTrialResult(
            medicine_name=trial_input.medicine_name,
            overall_safety_rating=safety_rating,
            success_rate=round(success_rate, 3),
            trial_results=trial_results,
            demographic_analysis=demographic_analysis,
            recommendations=recommendations
        )
    
    def _simulate_individual_response(self, twin: SyntheticTwin, medicine_name: str) -> TrialResult:
        """Simulate individual twin's response to the drug"""
        
        # Get ethnicity-based response modifiers
        ethnicity_response = self.ethnicity_drug_responses.get(twin.ethnicity, {"sensitivity": 1.0})
        sensitivity_modifier = ethnicity_response["sensitivity"]
        
        # Base safety score (random but influenced by health profile)
        base_safety = random.uniform(0.5, 0.9)
        
        # Adjust based on health profile
        health_risks = [v for v in twin.health_profile.values() if v == "high"]
        if len(health_risks) >= 2:
            base_safety *= 0.8  # Higher risk patients have lower safety scores
        elif len(health_risks) == 1:
            base_safety *= 0.9
        
        # Apply ethnicity sensitivity
        safety_score = base_safety * (2 - sensitivity_modifier)  # Higher sensitivity = lower safety
        safety_score = max(0.1, min(1.0, safety_score))  # Clamp between 0.1 and 1.0
        
        # Determine risk level
        if safety_score >= 0.8:
            risk_level = "Low"
        elif safety_score >= 0.6:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        # Generate side effects based on risk level and health profile
        side_effects = self._generate_side_effects(risk_level, twin.health_profile)
        
        # Calculate efficacy (generally inversely related to side effects)
        efficacy_score = random.uniform(0.6, 0.95)
        if len(side_effects) > 3:
            efficacy_score *= 0.8
        elif len(side_effects) > 1:
            efficacy_score *= 0.9
        
        # Demographic group classification
        demographic_group = f"{twin.ethnicity} {self._get_age_group(twin.age)}"
        
        return TrialResult(
            twin_id=twin.twin_id,
            twin_name=twin.name,
            safety_score=round(safety_score, 3),
            risk_level=risk_level,
            side_effects=side_effects,
            efficacy_score=round(efficacy_score, 3),
            demographic_group=demographic_group
        )
    
    def _get_age_group(self, age: int) -> str:
        """Classify age into groups"""
        if age < 18:
            return "Pediatric"
        elif age < 65:
            return "Adult"
        else:
            return "Elderly"
    
    def _generate_side_effects(self, risk_level: str, health_profile: Dict[str, str]) -> List[str]:
        """Generate realistic side effects based on risk level and health profile"""
        side_effects = []
        
        # Determine number of side effects based on risk level
        if risk_level == "High":
            num_effects = random.randint(2, 5)
        elif risk_level == "Medium":
            num_effects = random.randint(1, 3)
        else:
            num_effects = random.randint(0, 2)
        
        # Select side effects based on health profile
        available_effects = []
        
        # Add cardiovascular effects if at risk
        if health_profile.get("cardiovascular_risk") == "high":
            available_effects.extend(self.drug_side_effects["cardiovascular"])
        
        # Add general effects
        for category in ["gastrointestinal", "neurological", "dermatological"]:
            available_effects.extend(self.drug_side_effects[category])
        
        # Randomly select side effects
        if available_effects and num_effects > 0:
            side_effects = random.sample(available_effects, min(num_effects, len(available_effects)))
        
        return side_effects
    
    def _generate_recommendations(self, trial_results: List[TrialResult], 
                                demographic_analysis: Dict[str, Dict[str, float]]) -> List[str]:
        """Generate clinical recommendations based on trial results"""
        recommendations = []
        
        # Overall safety recommendation
        avg_safety = sum(r.safety_score for r in trial_results) / len(trial_results)
        if avg_safety >= 0.8:
            recommendations.append("Drug shows good safety profile across all demographic groups")
        elif avg_safety >= 0.6:
            recommendations.append("Drug requires careful monitoring and dosage adjustment")
        else:
            recommendations.append("Drug shows significant safety concerns - further testing recommended")
        
        # Demographic-specific recommendations
        for demo_group, metrics in demographic_analysis.items():
            if metrics["avg_safety"] < 0.6:
                recommendations.append(f"Exercise caution when prescribing to {demo_group} patients")
            elif metrics["avg_efficacy"] > 0.8:
                recommendations.append(f"Drug shows high efficacy in {demo_group} population")
        
        # Side effect recommendations
        common_side_effects = {}
        for result in trial_results:
            for effect in result.side_effects:
                common_side_effects[effect] = common_side_effects.get(effect, 0) + 1
        
        frequent_effects = [effect for effect, count in common_side_effects.items() 
                          if count >= len(trial_results) * 0.4]
        
        if frequent_effects:
            recommendations.append(f"Monitor patients for common side effects: {', '.join(frequent_effects)}")
        
        return recommendations