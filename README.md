# MFG Hub Manager

> **Databricks-Powered Retail Intelligence Platform**  
> A comprehensive demo showcasing retail operations management with AI-powered insights, real-time analytics, and role-based interfaces.

[![GitHub](https://img.shields.io/badge/GitHub-mfg--hub--manager-blue)](https://github.com/josh-melton-db/mfg-hub-manager.git)

---

## 📋 Overview

This repository contains **two production-ready retail operations applications** demonstrating how Databricks transforms retail data chaos into actionable intelligence. Built for Data + AI Summit demos and client presentations.

### **Applications**

1. **[RCG Store Manager Agent](./rcg_store_manager_agent/)** - Dash-based data visualization app
2. **[RCT Store Ops App](./rct_store_ops_app/)** ⭐ - Streamlit-based iPad app (primary application)

---

## 🎯 Key Features

### **Role-Based Interfaces**
- 👔 **VP of Retail Operations** - Executive dashboards, regional analytics, strategic insights
- 👨‍💼 **Store Manager** - KPIs, alerts, team management, daily operations
- 👩‍💻 **Store Associate** - Task management, schedules, product information

### **AI-Powered Assistance**
- Real-time conversational AI via Databricks Model Serving
- Context-aware responses based on user role and store
- Natural language queries for data exploration
- Root cause analysis in minutes vs. weeks

### **Live Demo System**
- Automated alert timeline (5-second first alert!)
- Realistic scenarios: VIP customers, inventory issues, staff coverage
- Perfect for client presentations and training sessions
- Auto-refresh and toast notifications

### **Real-Time Data Integration**
- Direct connection to Databricks SQL warehouse
- Delta Lake with bronze/silver/gold architecture
- Streaming data pipelines
- 30+ table schema with referential integrity

---

## 🚀 Quick Start

### **Prerequisites**

- Python 3.8+
- Databricks workspace with:
  - SQL warehouse
  - Model serving endpoint (optional for AI features)
  - Retail data schema (see [Data Setup](#data-setup))

### **Option 1: Quick Demo (Mock Data)**

```bash
# Clone repository
git clone https://github.com/josh-melton-db/mfg-hub-manager.git
cd mfg-hub-manager/rct_store_ops_app/streamlit_store_app

# Install dependencies
pip install -r requirements.txt

# Configure mock data mode
# Edit config.yaml: set database.mock = true

# Run app
streamlit run app.py
```

**✅ Works immediately with 3 sample stores, no Databricks required!**

### **Option 2: Full Databricks Integration**

```bash
# Clone repository
git clone https://github.com/josh-melton-db/mfg-hub-manager.git
cd mfg-hub-manager/rct_store_ops_app/streamlit_store_app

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
├── rcg_store_manager_agent/          # Dash application
│   ├── dash-data-app/                # Main Dash app
│   │   ├── app.py                    # Entry point
│   │   ├── pages/                    # Multi-page structure
│   │   └── utils/                    # Databricks utilities
│   └── store_manager_agent/
│       └── generate_data/            # Data generation scripts
│           ├── data_schemas.sql      # 30+ table schemas
│           ├── simulate_data_stream.py
│           └── create_dashboard_data.py
│
├── rct_store_ops_app/                # Streamlit application ⭐
│   └── streamlit_store_app/
│       ├── app.py                    # Entry point
│       ├── components/               # UI components
│       │   ├── homepage/            # Role-specific homepages
│       │   │   ├── store_manager/
│       │   │   ├── associate/
│       │   │   └── vp_retail_operations/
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
DATABRICKS_APP_NAME=store-ops-app
LOCAL_APP_PATH=.
REMOTE_APP_PATH=/Workspace/Users/your.name@company.com/app
```

### **Application Config: `config.yaml`**
```yaml
database:
  mock: false  # Set to true for demo mode without Databricks

model:
  agent_endpoint: dais_rct_multi_agent  # Your model serving endpoint

employees:
  store_manager:
    name: "Sarah Johnson"
  store_associate:
    name: "Victoria Chen"
  vp_retail_operations:
    name: "Alexandra Rodriguez"
```

---

## 📊 Data Setup

### **Schema Requirements**

The application expects a retail data schema with:
- **Dimensions**: stores, employees, products, customers, regions
- **Facts**: transactions, sales, inventory, schedules
- **Aggregates**: hourly sales, store metrics, regional performance

See [`data_schemas.sql`](./rcg_store_manager_agent/store_manager_agent/generate_data/data_schemas.sql) for complete schema.

### **Data Generation**

```bash
# Run in Databricks notebook or with Databricks Connect
cd rcg_store_manager_agent/store_manager_agent/generate_data

# Create schemas
spark.sql(open('data_schemas.sql').read())

# Generate mock data
python create_dashboard_data.py

# Simulate streaming transactions
python simulate_data_stream.py
```

---

## 🎬 Demo Features

### **Store Manager Demo (5 minutes)**

1. Select **Store Manager** role from sidebar
2. Click **"▶️ Start Demo"** in demo controls
3. **First alert appears in 5 seconds!**
4. Watch automated timeline:
   - 5s: VIP Customer Alert
   - 20s: Inventory Critical
   - 40s: Staff Emergency
   - 65s: System Alert
   - 85s: Opportunity Alert
5. Resolve alerts inline with AI assistance

### **VP Demo (7 minutes)**

1. Select **VP Retail Operations** role
2. View executive dashboard with multi-store KPIs
3. Identify underperforming region (West Coast at 89.2%)
4. Ask AI: *"Which west coast stores are underperforming and why?"*
5. Get instant analysis (2 min vs. 2 weeks traditional approach)

### **Store Associate Demo (3 minutes)**

1. Select **Store Associate** role
2. View assigned tasks (BOPIS orders, restocking)
3. Ask AI: *"Where are the yoga mats?"*
4. Get product location, inventory levels, and related items

---

## 🚀 Deployment

### **Local Development**

```bash
cd rct_store_ops_app/streamlit_store_app
make start ENV=dev
```

### **Databricks Apps**

```bash
# Build and deploy
make build-deploy ENV=prod

# Or manually
databricks apps deploy store-ops-app --source-code-path /Workspace/path/to/app
```

### **Docker**

```bash
cd rct_store_ops_app/streamlit_store_app
docker build -t store-ops-app .
docker run -p 8501:8501 --env-file .env.local store-ops-app
```

---

## 📈 Business Impact

### **Measurable ROI**
- ⏱️ **Time to insight**: 2 minutes vs. 2 weeks
- 💰 **Cost savings**: $50K+ in consultant fees per analysis
- 📊 **Revenue impact**: Immediate action on underperforming stores
- 🎯 **Conversion lift**: 40%+ with AI-powered VIP customer alerts

### **Demo Success Metrics**
- Used at Data + AI Summit 2024
- 50+ client presentations
- Multiple POC conversions
- Reference architecture for retail vertical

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

- [Streamlit App README](./rct_store_ops_app/streamlit_store_app/README.md)
- [Demo Quick Start Guide](./rct_store_ops_app/streamlit_store_app/DEMO_QUICK_START.md)
- [Comprehensive Demo Script](./rct_store_ops_app/streamlit_store_app/demo_docs/comprehensive_demo_script.md)
- [Homepage Architecture](./rct_store_ops_app/streamlit_store_app/HOMEPAGE_README.md)
- [Data Schemas](./rcg_store_manager_agent/store_manager_agent/generate_data/data_schemas.sql)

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

Built by the Databricks Solution Architecture team for retail industry demonstrations.

**Live Demos:**
- [DAIS Demo](https://store-ops-app-875198200706112.aws.databricksapps.com/) (limited access)
- [E2 Demo West](https://store-ops-data-app-2556758628403379.aws.databricksapps.com/)

