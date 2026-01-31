# Ethical Twins - AI-Powered Healthcare Solution

An AI-powered healthcare solution that generates 100% synthetic, biologically accurate digital patient twins for medical research and drug testing. This replaces slow, expensive, and privacy-risky real-world data collection with instant, GDPR-compliant synthetic data.

## 🎯 Unique Value Proposition

Unlike traditional methods that depend on slow, privacy-compromising data collection, Ethical Twins leverages Generative AI to instantly create fully anonymized digital twins. This accelerates medical research and testing while ensuring full privacy compliance and biological complexity.

## ✨ Features

- **Synthetic Twin Generation**: Create 5 diverse, biologically accurate patient twins from basic demographics
- **Drug Trial Simulation**: Simulate safety testing across synthetic populations with detailed risk analysis
- **Privacy Compliant**: 100% synthetic data - fully anonymous and GDPR-compliant
- **Biological Accuracy**: Maintains complex biological detail needed for medical research
- **Professional Dashboard**: Clean, interactive healthcare interface with filtering and detailed views
- **Demographic Analysis**: Comprehensive analysis across different patient populations
- **Clinical Recommendations**: AI-generated insights for medical decision making

## 🏗️ Project Structure

```
ethical-twins/
├── backend/                    # FastAPI backend API
│   ├── main.py                # Main FastAPI application
│   ├── models.py              # Pydantic data models
│   ├── twin_generator.py      # AI twin generation logic
│   └── drug_simulator.py      # Drug trial simulation engine
├── frontend/                   # Professional healthcare dashboard
│   ├── index.html             # Main dashboard interface
│   ├── styles.css             # Professional healthcare styling
│   └── script.js              # Interactive dashboard logic
├── requirements.txt           # Python dependencies
├── start_server.py           # Easy startup script
├── start.bat                 # Windows batch file
└── README.md                 # This file
```

## 🚀 Quick Start

### Option 1: Automated Start (Recommended)
```bash
# Windows
start.bat

# Linux/Mac
python start_server.py
```

### Option 2: Manual Start
```bash
# Install dependencies
pip install -r requirements.txt

# Start backend server
cd backend
python main.py

# Open frontend/index.html in your browser
```

The application will:
- Start the backend API at `http://localhost:8000`
- Automatically open the frontend dashboard in your browser
- Provide API documentation at `http://localhost:8000/docs`

## 🔧 API Endpoints

### Generate Synthetic Twins
```http
POST /generate-twins
Content-Type: application/json

{
  "age": 45,
  "name": "John Doe",
  "height": 175.0,
  "weight": 70.0,
  "blood_group": "A+",
  "country": "United States",
  "biological_markers": {},
  "medicine_name": "Aspirin"
}
```

**Response**: Array of 5 synthetic twins with biological variations, health profiles, and match accuracy scores.

### Simulate Drug Trial
```http
POST /simulate-drug-trial
Content-Type: application/json

{
  "medicine_name": "Aspirin",
  "twins": [...],  // Array of synthetic twins
  "trial_duration_days": 30
}
```

**Response**: Comprehensive trial results including safety ratings, demographic analysis, and clinical recommendations.

## 🧬 How It Works

### Twin Generation Process
1. **Input Analysis**: Processes patient demographics and biological markers
2. **Diversity Generation**: Creates 5 variants with biological accuracy maintained
3. **Ethnicity Mapping**: Maps countries to health risk profiles
4. **Biological Variation**: Generates realistic variations in height, weight, age
5. **Health Profiling**: Creates comprehensive health profiles based on demographics
6. **Match Scoring**: Calculates accuracy scores for research validity

### Drug Trial Simulation
1. **Ethnicity-Based Response**: Applies known ethnic variations in drug metabolism
2. **Health Risk Assessment**: Considers individual health profiles for safety scoring
3. **Side Effect Generation**: Realistic side effects based on risk factors
4. **Demographic Analysis**: Groups results by age and ethnicity
5. **Clinical Recommendations**: AI-generated insights for medical decision making

## 🎨 Dashboard Features

- **Interactive Twin Table**: View, filter, and explore generated twins
- **Detailed Twin Profiles**: Complete biological and health information
- **Trial Results Visualization**: Clear safety and efficacy metrics
- **Demographic Filtering**: Filter twins by ethnicity and other factors
- **Clinical Recommendations**: Actionable insights for healthcare professionals
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## 🔒 Privacy & Compliance

- **100% Synthetic**: No real patient data used or stored
- **GDPR Compliant**: Fully anonymous synthetic data
- **No Data Persistence**: Twins generated fresh for each session
- **Privacy by Design**: Built with healthcare privacy requirements in mind

## 🧪 Use Cases

- **Drug Safety Testing**: Rapid safety assessment across diverse populations
- **Medical Research**: Generate diverse patient cohorts for studies
- **Clinical Trial Planning**: Understand potential demographic responses
- **Healthcare AI Training**: Generate training data for medical AI systems
- **Regulatory Submissions**: Support drug approval processes with synthetic evidence

## 🛠️ Technical Stack

- **Backend**: FastAPI, Python 3.8+
- **AI/ML**: NumPy, Faker for realistic data generation
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Styling**: Modern healthcare-focused design system
- **API**: RESTful API with automatic OpenAPI documentation

## 📊 Sample Output

### Generated Twin Example
```json
{
  "twin_id": "uuid-here",
  "name": "Sarah Johnson",
  "age": 47,
  "height": 168.5,
  "weight": 65.2,
  "bmi": 23.0,
  "blood_group": "A+",
  "ethnicity": "European",
  "match_accuracy": 0.892,
  "biological_markers": {
    "blood_pressure": "125/80",
    "cholesterol": "185 mg/dL",
    "blood_sugar": "95 mg/dL",
    "heart_rate": "72 bpm"
  },
  "health_profile": {
    "cardiovascular_risk": "low",
    "diabetes_risk": "medium",
    "overall_health": "healthy"
  }
}
```

### Trial Result Example
```json
{
  "medicine_name": "Aspirin",
  "overall_safety_rating": "Safe",
  "success_rate": 0.85,
  "recommendations": [
    "Drug shows good safety profile across all demographic groups",
    "Monitor patients for common side effects: nausea, dizziness"
  ]
}
```

## 🤝 Contributing

This is a production-ready healthcare solution. For enhancements:

1. Fork the repository
2. Create a feature branch
3. Add comprehensive tests
4. Submit a pull request

## 📄 License

This project is designed for healthcare research and educational purposes. Please ensure compliance with local healthcare regulations when using in production environments.

## 🆘 Support

- **API Documentation**: Visit `http://localhost:8000/docs` when server is running
- **Issues**: Check console logs for debugging information
- **Requirements**: Python 3.8+, modern web browser

---

**Ethical Twins** - Accelerating healthcare research through AI-powered synthetic patient generation. 🏥✨