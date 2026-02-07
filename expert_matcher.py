import json
import random

def load_experts(filepath="experts.json"):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def match_experts(company_industry: str, company_tags: list, count=3):
    """
    Matches experts based on industry overlap and expertise tags.
    """
    experts = load_experts()
    matched_experts = []
    
    # 1. Broad Filtering by Domain/Industry
    candidates = []
    for exp in experts:
        score = 0
        # Exact domain match
        if company_industry.lower() in exp['domain'].lower():
            score += 10
        
        # Tag matching
        for tag in company_tags:
            for exp_tag in exp['expertise_tags']:
                if tag.lower() in exp_tag.lower():
                    score += 5
        
        # Add some randomness to simulate human availability/selection variance
        score += random.random() * 2 
        
        if score > 0:
            candidates.append((score, exp))
    
    # Sort by score descending
    candidates.sort(key=lambda x: x[0], reverse=True)
    
    # Return top N
    return [c[1] for c in candidates[:count]]

if __name__ == "__main__":
    # Test Matching
    print("Testing Expert Matching for 'Artificial Intelligence'...")
    matches = match_experts("Artificial Intelligence", ["Robotics", "SaaS"], count=3)
    for m in matches:
        print(f"- [{m['title']}] {m['name']} (Score: High) - Domain: {m['domain']}")
