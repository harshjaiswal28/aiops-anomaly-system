OpenStack Logs → Parsing → Feature Engineering → ML Models → API → Visualization


OpenStack Logs
      ↓
Parsing Layer
      ↓
Feature Engineering
      ↓
Isolation Forest + Prophet
      ↓
Anomaly Decision Engine
      ↓
FastAPI Service
      ↓
Dashboard / Alerts

How this maps to your architecture
🔹 Data Layer
pandas, numpy
👉 Load + preprocess OpenStack logs
🔹 ML Layer
scikit-learn → Isolation Forest, PCA
prophet → forecasting
🔹 Service Layer
FastAPI

Example:

POST /detect-anomaly
GET /metrics
GET /root-cause
🔹 Observability Layer
loguru → logs for your own system
matplotlib → debugging graphs
🚀 Suggested Development Phases
🟢 Phase 1 (MVP – MUST DO)
Log parsing
Feature engineering
Isolation Forest
Basic visualization
🔵 Phase 2 (Strong project)
Add Prophet
Add PCA
Build FastAPI
🟣 Phase 3 (Standout project)
Kafka streaming
AWS integration
OpenSearch dashboard
💬 How to describe this stack in interviews


“I designed a modular AIOps system using Python, leveraging scikit-learn for anomaly detection, Prophet for time-series forecasting, and FastAPI for serving models as APIs. The system is extensible with Kafka for streaming and OpenSearch for log indexing.”