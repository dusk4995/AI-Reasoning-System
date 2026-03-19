import networkx as nx

G = nx.Graph()

G.add_edge("Fever", "Flu")
G.add_edge("Cough", "Flu")
G.add_edge("Headache", "Migraine")
G.add_edge("Nausea", "Migraine")
G.add_edge("Sneezing", "Cold")
G.add_edge("Runny Nose", "Cold")

disease_data = {
    "Flu": {
        "symptoms": ["Fever", "Cough"],
        "treatment": "Rest, hydration, paracetamol"
    },
    "Migraine": {
        "symptoms": ["Headache", "Nausea"],
        "treatment": "Pain relievers, rest"
    },
    "Cold": {
        "symptoms": ["Sneezing", "Runny Nose"],
        "treatment": "Warm fluids, rest"
    }
}

def diagnose(symptoms):
    symptoms = [s.strip().capitalize() for s in symptoms]
    possible_diseases = []

    for disease, info in disease_data.items():
        if all(symptom in symptoms for symptom in info["symptoms"]):
            possible_diseases.append(disease)

    return possible_diseases

def explain(disease):
    if disease in disease_data:
        info = disease_data[disease]
        return f"Symptoms matched: {', '.join(info['symptoms'])}\nTreatment: {info['treatment']}"
    return "No information available"