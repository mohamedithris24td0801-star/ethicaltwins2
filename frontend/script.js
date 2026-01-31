class EthicalTwinsApp {
    constructor() {
        this.apiBaseUrl = 'http://localhost:8000';
        this.currentTwins = [];
        this.currentMedicine = '';
        
        this.initializeEventListeners();
    }

    initializeEventListeners() {
        // Form submission
        document.getElementById('patientForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.generateTwins();
        });

        // Run trial button
        document.getElementById('runTrialBtn').addEventListener('click', () => {
            this.runDrugTrial();
        });

        // Ethnicity filter
        document.getElementById('ethnicityFilter').addEventListener('change', (e) => {
            this.filterTwins(e.target.value);
        });

        // Modal close
        document.querySelector('.close').addEventListener('click', () => {
            this.closeModal();
        });

        // Close modal when clicking outside
        document.getElementById('twinModal').addEventListener('click', (e) => {
            if (e.target.id === 'twinModal') {
                this.closeModal();
            }
        });
    }

    async generateTwins() {
        const formData = new FormData(document.getElementById('patientForm'));
        const patientData = Object.fromEntries(formData.entries());
        
        // Convert numeric fields
        patientData.age = parseInt(patientData.age);
        patientData.height = parseFloat(patientData.height);
        patientData.weight = parseFloat(patientData.weight);
        
        this.currentMedicine = patientData.medicine_name;
        
        this.showLoading(true);
        
        try {
            const response = await fetch(`${this.apiBaseUrl}/generate-twins`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(patientData)
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const twins = await response.json();
            this.currentTwins = twins;
            this.displayTwins(twins);
            this.populateEthnicityFilter(twins);
            
            // Show twins section
            document.getElementById('twinsSection').style.display = 'block';
            document.getElementById('trialSection').style.display = 'none';
            
        } catch (error) {
            console.error('Error generating twins:', error);
            this.showError('Failed to generate synthetic twins. Please check if the backend server is running.');
        } finally {
            this.showLoading(false);
        }
    }

    displayTwins(twins) {
        const tbody = document.querySelector('#twinsTable tbody');
        tbody.innerHTML = '';

        twins.forEach(twin => {
            const row = document.createElement('tr');
            
            const accuracyClass = this.getAccuracyClass(twin.match_accuracy);
            
            row.innerHTML = `
                <td>${twin.name}</td>
                <td>${twin.age}</td>
                <td>${twin.height}</td>
                <td>${twin.weight}</td>
                <td>${twin.bmi}</td>
                <td>${twin.blood_group}</td>
                <td>${twin.ethnicity}</td>
                <td>
                    <span class="accuracy-badge ${accuracyClass}">
                        ${(twin.match_accuracy * 100).toFixed(1)}%
                    </span>
                </td>
                <td>
                    <button class="btn btn-info" onclick="app.showTwinDetails('${twin.twin_id}')">
                        <i class="fas fa-eye"></i> Details
                    </button>
                </td>
            `;
            
            tbody.appendChild(row);
        });
    }

    getAccuracyClass(accuracy) {
        if (accuracy >= 0.8) return 'accuracy-high';
        if (accuracy >= 0.6) return 'accuracy-medium';
        return 'accuracy-low';
    }

    populateEthnicityFilter(twins) {
        const ethnicities = [...new Set(twins.map(twin => twin.ethnicity))];
        const select = document.getElementById('ethnicityFilter');
        
        // Clear existing options except "All"
        select.innerHTML = '<option value="">All Ethnicities</option>';
        
        ethnicities.forEach(ethnicity => {
            const option = document.createElement('option');
            option.value = ethnicity;
            option.textContent = ethnicity;
            select.appendChild(option);
        });
    }

    filterTwins(ethnicity) {
        const rows = document.querySelectorAll('#twinsTable tbody tr');
        
        rows.forEach(row => {
            const twinEthnicity = row.cells[6].textContent;
            if (!ethnicity || twinEthnicity === ethnicity) {
                row.style.display = '';
            } else {
                row.style.display = 'none';
            }
        });
    }

    showTwinDetails(twinId) {
        const twin = this.currentTwins.find(t => t.twin_id === twinId);
        if (!twin) return;

        const detailsHtml = `
            <div class="detail-section">
                <h4>Basic Information</h4>
                <div class="detail-grid">
                    <div class="detail-item">
                        <span class="detail-label">Name:</span>
                        <span class="detail-value">${twin.name}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Age:</span>
                        <span class="detail-value">${twin.age} years</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Height:</span>
                        <span class="detail-value">${twin.height} cm</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Weight:</span>
                        <span class="detail-value">${twin.weight} kg</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">BMI:</span>
                        <span class="detail-value">${twin.bmi}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Blood Group:</span>
                        <span class="detail-value">${twin.blood_group}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Ethnicity:</span>
                        <span class="detail-value">${twin.ethnicity}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Match Accuracy:</span>
                        <span class="detail-value">${(twin.match_accuracy * 100).toFixed(1)}%</span>
                    </div>
                </div>
            </div>

            <div class="detail-section">
                <h4>Biological Markers</h4>
                <div class="detail-grid">
                    ${Object.entries(twin.biological_markers).map(([key, value]) => `
                        <div class="detail-item">
                            <span class="detail-label">${this.formatLabel(key)}:</span>
                            <span class="detail-value">${value}</span>
                        </div>
                    `).join('')}
                </div>
            </div>

            <div class="detail-section">
                <h4>Health Profile</h4>
                <div class="detail-grid">
                    ${Object.entries(twin.health_profile).map(([key, value]) => `
                        <div class="detail-item">
                            <span class="detail-label">${this.formatLabel(key)}:</span>
                            <span class="detail-value">${this.formatHealthValue(value)}</span>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;

        document.getElementById('twinDetails').innerHTML = detailsHtml;
        document.getElementById('twinModal').style.display = 'flex';
    }

    formatLabel(key) {
        return key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
    }

    formatHealthValue(value) {
        const valueMap = {
            'low': '🟢 Low',
            'medium': '🟡 Medium', 
            'high': '🔴 High',
            'healthy': '✅ Healthy',
            'moderate_risk': '⚠️ Moderate Risk',
            'requires_monitoring': '🔍 Requires Monitoring'
        };
        return valueMap[value] || value;
    }

    closeModal() {
        document.getElementById('twinModal').style.display = 'none';
    }

    async runDrugTrial() {
        if (this.currentTwins.length === 0) {
            this.showError('Please generate synthetic twins first.');
            return;
        }

        const trialData = {
            medicine_name: this.currentMedicine,
            twins: this.currentTwins,
            trial_duration_days: 30
        };

        this.showLoading(true);

        try {
            const response = await fetch(`${this.apiBaseUrl}/simulate-drug-trial`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(trialData)
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const trialResults = await response.json();
            this.displayTrialResults(trialResults);
            
            // Show trial results section
            document.getElementById('trialSection').style.display = 'block';
            document.getElementById('trialSection').scrollIntoView({ behavior: 'smooth' });
            
        } catch (error) {
            console.error('Error running drug trial:', error);
            this.showError('Failed to run drug trial simulation. Please try again.');
        } finally {
            this.showLoading(false);
        }
    }

    displayTrialResults(results) {
        const safetyClass = this.getSafetyClass(results.overall_safety_rating);
        
        const resultsHtml = `
            <div class="trial-overview">
                <div class="metric-card">
                    <div class="metric-value ${safetyClass}">${results.overall_safety_rating}</div>
                    <div class="metric-label">Overall Safety Rating</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${(results.success_rate * 100).toFixed(1)}%</div>
                    <div class="metric-label">Success Rate</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${results.trial_results.length}</div>
                    <div class="metric-label">Patients Tested</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">${results.medicine_name}</div>
                    <div class="metric-label">Medicine Tested</div>
                </div>
            </div>

            <div class="trial-results-table">
                <h3>Individual Results</h3>
                <div class="twins-table-container">
                    <table class="twins-table">
                        <thead>
                            <tr>
                                <th>Patient Name</th>
                                <th>Demographic Group</th>
                                <th>Safety Score</th>
                                <th>Risk Level</th>
                                <th>Efficacy Score</th>
                                <th>Side Effects</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${results.trial_results.map(result => `
                                <tr>
                                    <td>${result.twin_name}</td>
                                    <td>${result.demographic_group}</td>
                                    <td>${(result.safety_score * 100).toFixed(1)}%</td>
                                    <td><span class="risk-${result.risk_level.toLowerCase()}">${result.risk_level}</span></td>
                                    <td>${(result.efficacy_score * 100).toFixed(1)}%</td>
                                    <td class="side-effects">${result.side_effects.join(', ') || 'None reported'}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            </div>

            <div class="recommendations">
                <h4><i class="fas fa-lightbulb"></i> Clinical Recommendations</h4>
                <ul>
                    ${results.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                </ul>
            </div>

            <div class="demographic-analysis" style="margin-top: 30px;">
                <h3>Demographic Analysis</h3>
                <div class="trial-overview">
                    ${Object.entries(results.demographic_analysis).map(([group, metrics]) => `
                        <div class="metric-card">
                            <div class="metric-value">${(metrics.avg_safety * 100).toFixed(1)}%</div>
                            <div class="metric-label">${group} Safety</div>
                            <small>Efficacy: ${(metrics.avg_efficacy * 100).toFixed(1)}%</small>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;

        document.getElementById('trialResults').innerHTML = resultsHtml;
    }

    getSafetyClass(rating) {
        if (rating === 'Safe') return 'safety-safe';
        if (rating === 'Moderate Risk') return 'safety-moderate';
        return 'safety-high';
    }

    showLoading(show) {
        document.getElementById('loadingOverlay').style.display = show ? 'flex' : 'none';
    }

    showError(message) {
        alert(message); // In a production app, you'd want a better error display
    }
}

// Initialize the app when the page loads
const app = new EthicalTwinsApp();