from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enables cross-origin requests from the HTML frontend

@app.route('/api/analyze', methods=['POST'])
def analyze_energy():
    data = request.json
    
    monthly_bill = float(data.get('bill', 0))
    kwh_units = float(data.get('kwh', 0))
    property_type = data.get('type', 'residential')
    
    # Predictive Analytics Algorithm Logic
    base_cost_per_unit = monthly_bill / kwh_units if kwh_units > 0 else 10
    
    # Calculate estimated energy waste (15% base idle waste factor)
    waste_percentage = 0.18 if property_type == 'commercial' else 0.12
    projected_savings = round(monthly_bill * waste_percentage, 2)
    
    # Calculate Carbon Emissions (Average ~0.85 kg CO2 per kWh)
    co2_emissions_kg = kwh_units * 0.85
    co2_reduction_tons = round((co2_emissions_kg * waste_percentage) / 1000, 2)
    
    # Calculate System Efficiency Score
    efficiency_rating = max(30, min(95, int(100 - (waste_percentage * 200))))
    
    # Recommendation logic engine
    if property_type == 'commercial':
        recommendation = "Deploy Automated Smart HVAC Schedule & Shift heavy machinery load off peak hours (10 PM)."
    else:
        recommendation = "Upgrade living space illumination array to Smart LEDs & install automatic smart plugs on standby devices."

    return jsonify({
        "status": "success",
        "projected_savings": projected_savings,
        "co2_reduction_tons": co2_reduction_tons,
        "efficiency_rating": efficiency_rating,
        "immediate_recommendation": recommendation
    })

if __name__ == '__main__':
    print("Starting GreenTwin Python AI Engine on http://127.0.0.1:5000")
    app.run(port=5000, debug=True)