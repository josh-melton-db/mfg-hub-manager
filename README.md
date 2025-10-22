# MFG Hub Manager

> **Databricks-Powered Logistics Intelligence Platform**  
> A comprehensive demo showcasing logistics hub operations management with AI-powered insights, real-time analytics, and role-based interfaces.

[![GitHub](https://img.shields.io/badge/GitHub-mfg--hub--manager-blue)](https://github.com/josh-melton-db/mfg-hub-manager.git)

---

## 📋 Overview

This repository contains **two production-ready logistics operations applications** demonstrating how Databricks transforms logistics data chaos into actionable intelligence. Built for Data + AI Summit demos and client presentations.

### **Applications**

1. **[Logistics Hub Manager Agent](./logistics_hub_manager_agent/)** - Dash-based data visualization app
2. **[Logistics Hub Ops App](./logistics_hub_ops_app/)** ⭐ - Streamlit-based iPad app (primary application)

---

## 🎯 Key Features

### **Role-Based Interfaces**
- 👔 **VP of Logistics Operations** - Executive dashboards, regional analytics, strategic insights
- 👨‍💼 **Hub Manager** - KPIs, alerts, team management, daily operations
- 👩‍💻 **Logistics Coordinator** - Task management, schedules, shipment information

### **AI-Powered Assistance**
- Real-time conversational AI via Databricks Model Serving
- Context-aware responses based on user role and hub
- Natural language queries for data exploration
- Root cause analysis in minutes vs. weeks

### **Live Demo System**
- Automated alert timeline (5-second first alert!)
- Realistic scenarios: Priority shipments, capacity issues, staff coverage
- Perfect for client presentations and training sessions
- Auto-refresh and toast notifications

### **Real-Time Data Integration**
- Direct connection to Databricks SQL warehouse
- Delta Lake with bronze/silver/gold architecture
- Streaming shipment data pipelines
- 30+ table schema with referential integrity

---

## 🚀 Quick Start

### **Prerequisites**

- Python 3.8+
- Databricks workspace with:
  - SQL warehouse
  - Model serving endpoint (optional for AI features)
  - Logistics data schema (see [Data Setup](#data-setup))

### **Option 1: Quick Demo (Mock Data)**

```bash
# Clone repository
git clone https://github.com/josh-melton-db/mfg-hub-manager.git
cd mfg-hub-manager/logistics_hub_ops_app/streamlit_store_app

# Install dependencies
pip install -r requirements.txt

# Configure mock data mode
# Edit config.yaml: set database.mock = true

# Run app
streamlit run app.py
```

**✅ Works immediately with 3 sample distribution hubs, no Databricks required!**

### **Option 2: Full Databricks Integration**

```bash
# Clone repository
git clone https://github.com/josh-melton-db/mfg-hub-manager.git
cd mfg-hub-manager/logistics_hub_ops_app/streamlit_store_app

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp env/dev.env.example env/dev.env
# Edit env/dev.env with your Databricks warehouse ID

# Create .env.local in project root
cat > .env.local << EOF
DATABRICKS_HOST=your-workspace.cloud.databricks.com
DATABRICKS_TOKEN=dapi-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
EOF

# Set database.mock = false in config.yaml

# Run with environment
make start ENV=dev
```

---

## 📦 Repository Structure

```
mfg-hub-manager/
├── logistics_hub_manager_agent/      # Dash application
│   ├── dash-data-app/                # Main Dash app
│   │   ├── app.py                    # Entry point
│   │   ├── pages/                    # Multi-page structure
│   │   └── utils/                    # Databricks utilities
│   └── hub_manager_agent/
│       └── generate_data/            # Data generation scripts
│           ├── data_schemas.sql      # 30+ table schemas
│           ├── simulate_data_stream.py
│           └── create_dashboard_data.py
│
├── logistics_hub_ops_app/            # Streamlit application ⭐
│   └── streamlit_store_app/
│       ├── app.py                    # Entry point
│       ├── components/               # UI components
│       │   ├── homepage/            # Role-specific homepages
│       │   │   ├── hub_manager/
│       │   │   ├── line_team_lead/
│       │   │   └── vp_operations/
│       │   ├── chat.py              # AI assistant
│       │   └── metrics.py           # KPI cards
│       ├── utils/                    # Core utilities
│       │   ├── database.py          # Databricks SQL
│       │   ├── model_serving.py     # AI endpoints
│       │   └── store_context.py     # Session management
│       ├── styles/                   # Theme system
│       ├── demo_docs/               # Demo scripts
│       ├── config.yaml              # App configuration
│       ├── app.yaml                 # Databricks App config
│       └── Makefile                 # Deployment commands
│
└── README.md                         # This file
```

---

## 🛠️ Configuration

### **Environment Variables**

**Project Root: `.env.local`**
```bash
DATABRICKS_HOST=your-workspace.cloud.databricks.com
DATABRICKS_TOKEN=dapi-xxxxxxxxxx
```

**App-Specific: `env/{environment}.env`**
```bash
DATABRICKS_WAREHOUSE_ID=abc123def456
DATABRICKS_APP_NAME=logistics-hub-ops-app
LOCAL_APP_PATH=.
REMOTE_APP_PATH=/Workspace/Users/your.name@company.com/app
```

### **Application Config: `config.yaml`**
```yaml
database:
  mock: false  # Set to true for demo mode without Databricks

model:
  agent_endpoint: logistics_operations_agent  # Your model serving endpoint

employees:
  hub_manager:
    name: "Sarah Johnson"
  logistics_coordinator:
    name: "Victoria Chen"
  vp_logistics_operations:
    name: "Alexandra Rodriguez"
```

---

## 📊 Data Setup

### **Schema Requirements**

The application expects a logistics data schema with:
- **Dimensions**: hubs, employees, packages, carriers, regions
- **Facts**: shipments, deliveries, inventory, schedules
- **Aggregates**: hourly throughput, hub metrics, regional performance

See [`data_schemas.sql`](./logistics_hub_manager_agent/hub_manager_agent/generate_data/data_schemas.sql) for complete schema.

### **Data Generation**

```bash
# Run in Databricks notebook or with Databricks Connect
cd logistics_hub_manager_agent/hub_manager_agent/generate_data

# Create schemas
spark.sql(open('data_schemas.sql').read())

# Generate mock data
python create_dashboard_data.py

# Simulate streaming shipments
python simulate_data_stream.py
```

---

## 🎬 Demo Features

### **Hub Manager Demo (5 minutes)**

1. Select **Hub Manager** role from sidebar
2. Click **"▶️ Start Demo"** in demo controls
3. **First alert appears in 5 seconds!**
4. Watch automated timeline:
   - 5s: Priority Shipment Alert
   - 20s: Capacity Critical
   - 40s: Staff Emergency
   - 65s: System Alert
   - 85s: Route Optimization Alert
5. Resolve alerts inline with AI assistance

### **VP Demo (7 minutes)**

1. Select **VP Logistics Operations** role
2. View executive dashboard with multi-hub KPIs
3. Identify underperforming region (West Coast at 89.2%)
4. Ask AI: *"Which west coast hubs are underperforming and why?"*
5. Get instant analysis (2 min vs. 2 weeks traditional approach)

### **Logistics Coordinator Demo (3 minutes)**

1. Select **Logistics Coordinator** role
2. View assigned tasks (package processing, route assignments)
3. Ask AI: *"What's the status of the Memphis hub?"*
4. Get shipment status, capacity levels, and delivery schedules

---

## 🚀 Deployment

### **Local Development**

```bash
cd logistics_hub_ops_app/streamlit_store_app
make start ENV=dev
```

### **Databricks Apps**

```bash
# Build and deploy
make build-deploy ENV=prod

# Or manually
databricks apps deploy logistics-hub-ops-app --source-code-path /Workspace/path/to/app
```

### **Docker**

```bash
cd logistics_hub_ops_app/streamlit_store_app
docker build -t logistics-hub-ops-app .
docker run -p 8501:8501 --env-file .env.local logistics-hub-ops-app
```

---

## 📈 Business Impact

### **Measurable ROI**
- ⏱️ **Time to insight**: 2 minutes vs. 2 weeks
- 💰 **Cost savings**: $50K+ in consultant fees per analysis
- 📊 **Operational impact**: Immediate action on underperforming hubs
- 🎯 **Efficiency lift**: 40%+ with AI-powered route optimization alerts

### **Demo Success Metrics**
- Used at Data + AI Summit 2024
- 50+ client presentations
- Multiple POC conversions
- Reference architecture for logistics vertical

---

## 🔧 Tech Stack

### **Frontend**
- Streamlit 1.45+ (primary)
- Dash 2.9+ (legacy app)
- 20+ specialized Streamlit components
- Custom CSS theming system

### **Backend**
- Python 3.8+
- Databricks SQL Connector
- Databricks SDK
- MLflow for model serving

### **Data Platform**
- Databricks Unity Catalog
- Delta Lake (bronze/silver/gold)
- SQL Warehouse
- Databricks Connect for Spark

### **AI/ML**
- Databricks Model Serving
- Agent Framework
- MLflow Tracking
- Custom tools & RAG

---

## 📖 Documentation

- [Streamlit App README](./logistics_hub_ops_app/streamlit_store_app/README.md)
- [Demo Quick Start Guide](./logistics_hub_ops_app/streamlit_store_app/DEMO_QUICK_START.md)
- [Comprehensive Demo Script](./logistics_hub_ops_app/streamlit_store_app/demo_docs/comprehensive_demo_script.md)
- [Homepage Architecture](./logistics_hub_ops_app/streamlit_store_app/HOMEPAGE_README.md)
- [Data Schemas](./logistics_hub_manager_agent/hub_manager_agent/generate_data/data_schemas.sql)

---

## 🤝 Contributing

This is a demo/reference application. For production use:

1. Update hard-coded database references
2. Implement proper secrets management
3. Add authentication/authorization
4. Enhance error handling and logging
5. Add comprehensive testing
6. Optimize dependencies (570+ packages can be pruned)

---

## 📝 License

Copyright © 2025 Databricks. All rights reserved.

This is a demo application for educational and sales purposes.

---

## 🙋 Support

For questions or issues:
- Create an issue in this repository
- Contact: josh.melton@databricks.com
- Databricks Community Forum

---

## 🌟 Acknowledgments

Built by the Databricks Solution Architecture team for logistics industry demonstrations.

**Live Demos:**
- [DAIS Demo](https://logistics-hub-ops-app-875198200706112.aws.databricksapps.com/) (limited access)
- [E2 Demo West](https://logistics-hub-ops-data-app-2556758628403379.aws.databricksapps.com/)

