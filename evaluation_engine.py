import json
from llm_client import DeepSeekClient
from deep_research import search_company_info
from expert_matcher import match_experts

class EvaluationEngine:
    def __init__(self):
        self.llm = DeepSeekClient()
        with open("evaluation_metrics.json", "r", encoding="utf-8") as f:
            self.metrics = json.load(f)

    def generate_expert_prompt(self, expert, company_data):
        """
        Constructs the prompt for a specific expert persona.
        """
        metrics_str = json.dumps(self.metrics['dimensions'], indent=2, ensure_ascii=False)
        return f"""
You are {expert['name']}, a {expert['title']} with expertise in {expert['domain']}.
Your specific evaluation style/bias is: {expert['evaluation_style']['bias']}.
You strictness level is {expert['evaluation_style']['strictness']}/10.

Your Task: Evaluate the following company based on the provided technology evaluation metrics.

Company Data:
{json.dumps(company_data, indent=2)}

Evaluation Metrics:
{metrics_str}

Instructions:
1. Analyze the company data critically from your professional perspective.
2. Score each of the 5 main dimensions (0-100).
3. Provide a brief rationale for each score, citing specific evidence from the data.
4. Give a final recommendation (Pass / Fail / Discuss).

**IMPORTANT**: All rationales and comments MUST be written in SIMPLIFIED CHINESE (简体中文).

Output Format: Provide ONLY a valid JSON object with the following structure:
{{
  "expert_name": "{expert['name']}",
  "scores": {{
    "scientific_value": <0-100>,
    "technical_value": <0-100>,
    "economic_value": <0-100>,
    "social_cultural_value": <0-100>,
    "transformation_promotion": <0-100>
  }},
  "rationales": {{
    "scientific_value": "...",
    "technical_value": "...",
    "economic_value": "...",
    "social_cultural_value": "...",
    "transformation_promotion": "..."
  }},
  "final_recommendation": "Pass/Fail/Discuss",
  "summary_comment": "..."
}}
"""

    def run_evaluation(self, company_name):
        print(f"--- Starting Evaluation for {company_name} ---")
        
        # 1. Search
        print(f"Step 1: Deep Research...")
        company_data = search_company_info(company_name)
        if "error" in company_data:
            print(f"Search Failed: {company_data['error']}")
            return
            
        # 2. Match Experts
        print(f"Step 2: Matching Experts...")
        # Extract industry/tags from company data (Mocking tag extraction for now)
        industry = company_data.get('industry', 'Technology')
        tags = ["AI", "Robotics"] # Placeholder
        experts = match_experts(industry, tags, count=1) # Limit to 1 for testing
        
        results = []
        
        # 3. Evaluation Loop
        print(f"Step 3: AI Expert Evaluation Loop ({len(experts)} Experts)...")
        for expert in experts:
            print(f"  > Expert {expert['name']} ({expert['title']}) is evaluating...")
            prompt = self.generate_expert_prompt(expert, company_data)
            
            # Call LLM
            response_text = self.llm.get_completion(
                system_prompt="You are a strict technology evaluator.",
                user_prompt=prompt
            )
            
            if response_text:
                try:
                    # Clean up markdown code blocks if present
                    cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
                    evaluation = json.loads(cleaned_text)
                    results.append(evaluation)
                    print(f"    - Recommendation: {evaluation['final_recommendation']}")
                except json.JSONDecodeError:
                    print(f"    - Error parsing JSON from expert {expert['name']}")
            else:
                print(f"    - No response from LLM for expert {expert['name']}")

        # 4. Aggregation (Simple Average)
        print(f"Step 4: Compiling Final Report...")
        final_score = 0
        if results:
            total_score = sum([sum(r['scores'].values())/5 for r in results])
            final_score = total_score / len(results)
        
        report = {
            "company": company_name,
            "final_score": round(final_score, 2),
            "expert_evaluations": results,
            "search_data": company_data  # Include raw search data for evidence
        }
        
        # Save Report
        filename = f"report_{company_name.replace(' ', '_')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
            
        print(f"Evaluation Complete. Report saved to {filename}")
        return report

if __name__ == "__main__":
    engine = EvaluationEngine()
    engine.run_evaluation("TechNova Robotics")
