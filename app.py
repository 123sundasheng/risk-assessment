from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from deep_research import search_company_info
from evaluation_engine import EvaluationEngine
import threading
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Initialize Engine
engine = EvaluationEngine()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    data = request.json
    company_name = data.get('company_name')
    if not company_name:
        return jsonify({"error": "Company name required"}), 400
    
    print(f"API Request: Search for {company_name}")
    result = search_company_info(company_name)
    return jsonify(result)

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    data = request.json
    company_name = data.get('company_name')
    if not company_name:
        return jsonify({"error": "Company name required"}), 400

    print(f"API Request: Evaluate {company_name}")
    
    # Run evaluation (Blocking for now, ideally async/background task)
    try:
        report = engine.run_evaluation(company_name)
        return jsonify(report)
    except Exception as e:
        print(f"Evaluation Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    # Return metrics definition (TRL, Dimensions)
    try:
        with open("evaluation_metrics.json", "r", encoding="utf-8") as f:
            metrics = json.load(f)
            return jsonify(metrics)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/experts', methods=['GET'])
def get_experts():
    # Return list of available experts (mock)
    # in real app, might read from experts.json
    try:
        with open("experts.json", "r", encoding="utf-8") as f:
            import json
            experts = json.load(f)
            # Return summary list
            summary = [{"id": e["id"], "name": e["name"], "title": e["title"], "domain": e["domain"]} for e in experts]
            return jsonify(summary)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    context = data.get('context', '') # Optional context from report
    
    if not user_message:
        return jsonify({"error": "Message required"}), 400

    try:
        from llm_client import DeepSeekClient
        llm = DeepSeekClient()
        
        system_prompt = f"""
        你是一个专业的商业尽职调查与技术评估助手。
        你的任务是回答用户关于公司评估、风险分析或技术指标的问题。
        
        如果提供了"当前评估上下文" (Context)，请基于该信息回答。
        请使用中文回答，保持专业、客观、简洁。
        
        当前评估上下文:
        {context[:2000] if context else "无特定上下文"}
        """
        
        response = llm.get_completion(system_prompt, user_message)
        return jsonify({"response": response})
    except Exception as e:
        print(f"Chat Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask API Server on port 5000...")
    app.run(debug=True, port=5000)
