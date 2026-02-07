import os
import json
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

# Deep Research Tool

def search_company_info(company_name: str):
    """
    Searches for information about a specific company.
    If TAVILY_API_KEY is present, uses it.
    Otherwise, falls back to `mock_search_data.json`.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    
    if api_key:
        print(f"DEBUG: Using Live Search API (Tavily) for {company_name}...")
        try:
            client = TavilyClient(api_key=api_key)
            # Perform a "deep" search query
            response = client.search(
                query=f"{company_name} business model financial health recent news technology analysis",
                search_depth="advanced",
                include_raw_content=False,
                max_results=5
            )
            
            # Transform Tavily response to match our internal format
            # Tavily returns {'results': [{'title':..., 'content':..., 'url':...}]}
            
            structured_data = {
                "company_name": company_name,
                "industry": "Unknown (Extracted from search)", # Ideally use LLM to extract this
                "description": f"Generated from real-time search for {company_name}",
                "search_results": [
                    {
                        "source": res.get('url', 'Unknown'),
                        "title": res.get('title', 'No Title'),
                        "date": "Recent", # Tavily doesn't always give date
                        "snippet": res.get('content', '')[:500] + "..."
                    } for res in response.get('results', [])
                ],
                "financials": {
                    "revenue": "Not extracted automatically",
                    "funding_stage": "Unknown", 
                    "burn_rate": "Unknown"
                }
            }
            return structured_data

        except Exception as e:
            print(f"Tavily Search Error: {e}")
            return {"error": str(e)}

    else:
        print(f"DEBUG: TAVILY_API_KEY not found. Using Mock Data for '{company_name}'...")
        try:
            with open("mock_search_data.json", "r", encoding="utf-8") as f:
                mock_db = json.load(f)
                
            for entry in mock_db:
                if company_name.lower() in entry['company_name'].lower():
                    entry['source'] = "MOCK_DATA"
                    return entry
            
            return {"error": f"No mock data found for {company_name}. Try 'TechNova Robotics'."}
            
        except FileNotFoundError:
            return {"error": "mock_search_data.json not found."}

if __name__ == "__main__":
    # Test the module
    print("--- Testing Deep Research (Tavily/Mock) ---")
    result = search_company_info("OpenAI")
    print(json.dumps(result, indent=2))
