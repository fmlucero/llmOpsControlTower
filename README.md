# LLM Ops Control Tower 🎛️

A production-grade Django full-stack application designed to **monitor, evaluate, and manage LLM API requests** across enterprise deployments.

While many AI portfolios focus solely on the Python scripts that generate text, real-world Machine Learning Engineering requires robust **LLMOps**: tracking costs, monitoring latency, managing API configurations dynamically, and implementing Human-in-the-loop (HITL) evaluation scoring.

## 🌟 Key Features

### 1. Centralized Model Management
- Define and toggle LLM model configurations (`temperature`, `max_tokens`, `provider`) dynamically via the Django Admin without redeploying code.

### 2. Comprehensive Request Monitoring
- A REST API built with **Django REST Framework (DRF)** allows external RAG systems or agentic swarms (like `enterprise-rag-ops` or `langgraph-swarm-orchestrator`) to `POST` their execution telemetry.
- Logs exact prompts, generated responses, execution latency, token counts, and calculates estimated USD costs per request.

### 3. Human-in-the-Loop (HITL) Evaluation
- Allows administrators or domain experts to review generated LLM responses and assign a qualitative **1-5 Score** to track model degradation or drift over time.

### 4. Interactive Dashboard
- A sleek, dark-themed dashboard styled with modern CSS and Glassmorphism.
- Visualizes key performance indicators (KPIs) and operational metrics using **Chart.js**.

---

## 🏗️ Repository Structure

```text
├── config/                   # Django Project Settings & Routing
├── dashboard/                # Frontend App (Views & Templates)
│   └── templates/dashboard/
│       ├── base.html
│       ├── overview.html
│       ├── requests_explorer.html
│       └── models_manager.html
├── monitor/                  # Backend App (Models & REST API)
│   ├── api.py                # DRF API Endpoints
│   ├── models.py             # SQLite/Postgres DB schema
│   ├── serializers.py        # Object Serialization for API
│   └── management/commands/
│       └── seed_data.py      # Automated mock data generator
├── manage.py
└── requirements.txt
```

## 🚀 How to Run Locally

1. **Clone & Install:**
   ```bash
   git clone https://github.com/fmlucero/llmOpsControlTower.git
   cd llmOpsControlTower
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Initialize Database & Seed Data:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   
   # Populates the dashboard with mock analytics for demonstration
   python manage.py seed_data
   ```

3. **Start the Control Tower Server:**
   ```bash
   python manage.py runserver
   ```
   Navigate to `http://localhost:8000/` to explore the operational dashboard.

## 🔌 API Usage

External services can log their LLM interactions by sending a `POST` request to the Control Tower:

```bash
POST http://localhost:8000/api/log/
Content-Type: application/json

{
    "model_name_used": "meta-llama/Meta-Llama-3-8B-Instruct",
    "prompt": "Summarize the financial report.",
    "response": "Here is the summary...",
    "latency_ms": 1250,
    "tokens_used": 450,
    "estimated_cost": 0.00045
}
```
