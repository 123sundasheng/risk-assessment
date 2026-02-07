import json
import random

# Domains relevant to Insurance/Tech Due Diligence
DOMAINS = [
    "Artificial Intelligence (LLM/CV)",
    "Cybersecurity & Data Privacy",
    "Fintech & Blockchain",
    "Insurance Actuarial Science",
    "Corporate Law & Compliance",
    "Cloud Infrastructure & SaaS",
    "Biotech & MedTech",
    "Enterprise Software",
    "Consumer Electronics",
    "ESG & Sustainability"
]

ROLES = [
    "Senior Industry Analyst",
    "Chief Technology Officer (CTO)",
    "Chief Risk Officer (CRO)",
    "Legal Counsel",
    "Lead Actuary",
    "Product Strategy VP",
    "Academic Researcher"
]

NAMES = {
    "first": ["James", "Wei", "Sarah", "Michael", "Elena", "David", "Li", "Anna", "Robert", "Emily", "Chen", "Priya", "Hiroshi", "Fatima", "John", "Emma"],
    "last": ["Smith", "Zhang", "Johnson", "Wang", "Brown", "Liu", "Wilson", "Chen", "Taylor", "Tanaka", "Lee", "Patel", "Kim", "Garcia", "Rodriguez", "Müller"]
}

# Evaluation preferences/biases
BIASES = [
    "Strict adherence to compliance",
    "Favors disruptive innovation",
    "Conservative risk appetite",
    "Focus on long-term scalability",
    "Prioritizes social impact",
    "Skeptical of unproven tech",
    "Data-driven & quantitative focus",
    "User-centric design focus"
]

def generate_experts(count=100):
    experts = []
    for i in range(count):
        domain = random.choice(DOMAINS)
        
        # Adjust roles based on domain
        if "Actuarial" in domain:
            role = "Lead Actuary"
        elif "Law" in domain:
            role = "Legal Counsel"
        else:
            role = random.choice(ROLES)

        expert = {
            "id": f"EXP_{i+1:03d}",
            "name": f"{random.choice(NAMES['first'])} {random.choice(NAMES['last'])}",
            "title": role,
            "domain": domain,
            "years_experience": random.randint(8, 35),
            "expertise_tags": [domain.split(" ")[0], random.choice(["Risk Assessment", "Market Analysis", "Tech Audit", "Financial Modeling"])],
            "evaluation_style": {
                "bias": random.choice(BIASES),
                "strictness": random.randint(1, 10),  # 1-10, 10 being very strict
                "focus_dimension": random.choice(["scientific_value", "technical_value", "economic_value", "social_cultural_value", "transformation_promotion"])
            },
            "bio": f"A seasoned {role} with over {random.randint(10,30)} years in {domain}. Known for {random.choice(['rigorous methodology', 'visionary insights', 'pragmatic analysis'])}."
        }
        experts.append(expert)
    
    return experts

if __name__ == "__main__":
    data = generate_experts(100)
    with open("experts.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Successfully generated {len(data)} expert profiles in experts.json")
