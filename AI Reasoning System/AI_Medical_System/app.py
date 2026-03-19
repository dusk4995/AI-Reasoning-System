from medical_module.medical import diagnose, explain

symptoms = input("Enter symptoms (comma-separated): ").split(",")

result = diagnose(symptoms)

if result:
    for disease in result:
        print(f"\nDiagnosis: {disease}")
        print(explain(disease))
else:
    print("No matching disease found")