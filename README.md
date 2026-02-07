# AI Risk Assessment System (企业智能风控评估系统)

An AI-powered due diligence and risk assessment platform for insurance targets, leveraging **DeepSeek V3** and a multi-agent architecture.

## 🚀 Features

*   **Deep Research**: Automated web crawling and information retrieval for target companies.
*   **5-Dimension Risk Model**: Quantitative assessment of Scientific, Technical, Economic, Social, and Transformation values.
*   **TRL Analysis**: Technology Readiness Level (1-9) evaluation based on evidence.
*   **AI Expert Council**: Simulation of 3 domain experts providing back-to-back reviews.
*   **Interactive Chat**: Context-aware AI assistant for Q&A on the assessment report.
*   **Modern UI**: Responsive, card-based dashboard with glassmorphism design.

## 🛠️ Technology Stack

*   **Backend**: Python 3.9+, Flask, OpenAI SDK (DeepSeek API)
*   **Frontend**: HTML5, TailwindCSS, Alpine.js, Chart.js
*   **AI Model**: DeepSeek-V3 / DeepSeek-R1

## 📦 Deployment Workflow

### Prerequisites

*   Python 3.9 or higher
*   Git
*   DeepSeek API Key

### Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/risk-assessment.git
    cd risk-assessment
    ```

2.  **Create Virtual Environment**
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Linux/Mac
    source .venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**
    *   Copy the example config file:
        ```bash
        cp .env.example .env
        ```
    *   Edit `.env` and fill in your API keys:
        ```ini
        DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
        ```

### Running the Application

1.  **Start the Server**
    ```bash
    python app.py
    ```

2.  **Access the Dashboard**
    Open your browser and navigate to: `http://localhost:5000`

## 📂 Project Structure

```
risk-assessment/
├── app.py                  # Main Flask application entry point
├── deep_research.py        # Web search and data retrieval module
├── evaluation_engine.py    # Core risk assessment logic & multi-agent orchestration
├── llm_client.py           # DeepSeek API client wrapper
├── experts.json            # Database of domain experts
├── evaluation_metrics.json # Definitions of metrics & scoring rules
├── templates/
│   └── index.html          # Frontend single-page application (SPA)
└── .env.example            # Template for environment variables
```

## 🔒 Security Note

*   **NEVER** commit your `.env` file to version control.
*   The `.gitignore` file is configured to exclude sensitive files.
*   Ensure your API keys are kept private.

## 📄 License

[MIT License](LICENSE)
