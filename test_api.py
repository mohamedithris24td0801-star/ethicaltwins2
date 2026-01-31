#!/usr/bin/env python3
"""
Simple test script to verify the Ethical Twins API functionality
"""

import json
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

from models import PatientInput, DrugTrialInput
from twin_generator import TwinGenerator
from drug_simulator import DrugSimulator

def test_twin_generation():
    """Test synthetic twin generation"""
    print("🧬 Testing Twin Generation...")
    
    # Create test patient input
    patient_data = PatientInput(
        age=45,
        name="Test Patient",
        height=175.0,
        weight=70.0,
        blood_group="A+",
        country="United States",
        medicine_name="Aspirin"
    )
    
    # Generate twins
    generator = TwinGenerator()
    twins = generator.generate_twins(patient_data)
    
    print(f"✅ Generated {len(twins)} synthetic twins")
    
    for i, twin in enumerate(twins, 1):
        print(f"   Twin {i}: {twin.name} ({twin.ethnicity}, Age {twin.age}, Accuracy: {twin.match_accuracy:.1%})")
    
    return twins

def test_drug_simulation(twins):
    """Test drug trial simulation"""
    print("\n💊 Testing Drug Trial Simulation...")
    
    # Create trial input
    trial_input = DrugTrialInput(
        medicine_name="Aspirin",
        twins=twins
    )
    
    # Run simulation
    simulator = DrugSimulator()
    results = simulator.simulate_trial(trial_input)
    
    print(f"✅ Trial completed for {results.medicine_name}")
    print(f"   Overall Safety: {results.overall_safety_rating}")
    print(f"   Success Rate: {results.success_rate:.1%}")
    print(f"   Recommendations: {len(results.recommendations)} generated")
    
    return results

def main():
    print("🏥 Ethical Twins API Test")
    print("=" * 40)
    
    try:
        # Test twin generation
        twins = test_twin_generation()
        
        # Test drug simulation
        results = test_drug_simulation(twins)
        
        print("\n🎉 All tests passed successfully!")
        print("✅ Backend is ready for use")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)