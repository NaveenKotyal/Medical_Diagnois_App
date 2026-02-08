import re

def extract_symptoms(text: str) -> list[str]:
    symptoms = re.findall(r"\b(headache|fever|nausea|fatigue|pain)\b", text.lower())
    return list(set(symptoms))


result = extract_symptoms("i hvave a mild headache and fever")
print(result)  # Output: ['headache', 'fever']