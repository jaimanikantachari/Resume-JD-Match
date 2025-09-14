# Simple skill extractor (can be extended with NLP)
SKILLS = [
    'Python', 'Java', 'C++', 'SQL', 'Machine Learning', 
    'Deep Learning', 'Flask', 'Django', 'API', 'Communication',
    'Cloud', 'AWS', 'Docker', 'Kubernetes', 'Data Analysis'
]

def extract_skills(text: str):
    text = text.lower()
    return [skill for skill in SKILLS if skill.lower() in text]
