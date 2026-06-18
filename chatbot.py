def get_response(question):
    q = question.lower()

    agriculture_data = {
        "rice": """
Rice grows best in temperatures between 20°C and 35°C.
Tips:
• Maintain sufficient water during growth.
• Use balanced NPK fertilizers.
• Monitor for pests such as stem borers.
• Harvest when grains turn golden yellow.
""",

        "maize": """
Maize requires fertile, well-drained soil.
Tips:
• Apply nitrogen fertilizer at proper stages.
• Avoid waterlogging.
• Maintain proper plant spacing.
• Control weeds during early growth.
""",

        "fertilizer": """
Fertilizer recommendations:
• Nitrogen (N): Promotes leaf growth.
• Phosphorus (P): Supports root development.
• Potassium (K): Improves crop strength.
Always perform soil testing before fertilizer application.
""",

        "pest": """
Pest Management:
• Inspect crops regularly.
• Remove infected plants.
• Encourage beneficial insects.
• Use pesticides only when necessary and according to guidelines.
""",

        "disease": """
Disease Management:
• Use disease-resistant varieties.
• Avoid excessive irrigation.
• Maintain field sanitation.
• Remove infected leaves promptly.
""",

        "irrigation": """
Irrigation Tips:
• Water early morning or evening.
• Avoid overwatering.
• Drip irrigation helps save water.
• Adjust watering according to weather conditions.
"""
    }

    for keyword, answer in agriculture_data.items():
        if keyword in q:
            return answer

    return """
I am an Agriculture Assistant 🌱

You can ask me about:
• Rice cultivation
• Maize cultivation
• Fertilizers
• Irrigation
• Pests
• Diseases
• Soil management

Please ask an agriculture-related question.
"""