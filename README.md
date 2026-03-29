<div align="center">

# 🌌 CogniExec 
### The High-Performance Autonomous Digital Executive

<br/>

[![Version](https://img.shields.io/badge/Version-2.0.0--beta-blueviolet?style=for-the-badge)](https://github.com/Ismail-2001)
[![Engine](https://img.shields.io/badge/Engine-Gemini_Pro-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![Architecture](https://img.shields.io/badge/Architecture-LangGraph_Orchestrator-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://langchain.com)
[![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](./LICENSE)

<br/>

> **"CogniExec eliminates the digital toll, allowing high-performers to reclaim compounding time and focus entirely on execution."**

CogniExec is an advanced, decoupled multi-agent orchestration architecture designed for executive-level productivity and asynchronous personal task automation. Through seamless deep integration with **Gmail**, **Google Calendar**, and **Notion**, CogniExec bypasses traditional notification clutter to autonomously synthesize data, orchestrate daily briefings, and manage priorities at scale.

[**Capabilities**](#-core-capabilities) • [**Architecture**](#-the-cogniexec-architecture) • [**Telemetry**](#-observability--tracing) • [**Deployment**](#-enterprise-grade-deployment)

---

</div>

## 💡 The Problem: The Cognitive Toll
Modern operators suffer from context fragmentation. Jumping between tools, triaging thousands of emails, and aligning calendars creates a compounding "Digital Toll"—draining deep work capacity before the actual work begins.

**CogniExec** shifts the paradigm from *passive tooling* to *proactive intelligence*.

## 🚀 Core Capabilities

### ⚡ Central Nervous System (Master Orchestrator)
The intelligent routing mesh of CogniExec. Utilizing semantic high-dimensional analysis, requests are intelligently routed to the most specialized agent subsystem. 
* **Intent Contextualization:** Differentiates nuanced requests (scheduling vs. data ingestion).
* **Cross-Subsystem Workflows:** Orchestrates massive simultaneous queries across Email, Tasks, and Calendar.

### 📧 Communications Intelligence Array (Gmail)
Far superior to traditional filtering. Acts as a high-fidelity intelligence layer over your inbox.
* **Auto-Synthesis:** Reduces thread complexity into actionable executive summaries.
* **Priority Escalation:** Intercepts noise and surfaces time-sensitive communications.

### 📅 Temporal Grid (Google Calendar)
Deterministic time orchestration.
* **Semantic Scheduling:** Translates natural language into rigid JSON objects for seamless API injection.
* **Conflict De-escalation:** Pre-emptively scans calendar topologies for structural temporal overlaps.

### ✅ Organizational Graph (Notion)
Persistence layer bridging the gap between thought and output.
* **Graph Mutation:** Rapid CRUD operations to update task states.
* **Brainstorm Conversion:** Instantly solidifies unstructured email directives into tracked Notion deliverables.

---

## 🏗️ The CogniExec Architecture

Under the hood, CogniExec runs a decoupled **LangGraph Multi-Agent** framework, guaranteeing robust fault-tolerance, independent subsystem scalability, and deterministic LLM routing.

```mermaid
graph TD
    User([User Request]) --> Telemetry[Observability & Logger Mesh]
    Telemetry --> Orchestrator{Master Control Orchestrator}
    
    subgraph Intelligence Subsystems
        Orchestrator --> EmailAgent[Email Actor Node]
        Orchestrator --> CalAgent[Calendar Actor Node]
        Orchestrator --> TaskAgent[Task Actor Node]
    end
    
    subgraph Integrated Ecosystem Connectors
        EmailAgent --> GmailAPI[Workspace REST API]
        CalAgent --> CalendarAPI[Google Cal API]
        TaskAgent --> NotionSDK[Notion State Graph]
    end
    
    subgraph Inference Core
        Orchestrator -.-> Gemini[Gemini Pro Foundation]
        EmailAgent -.-> Gemini
        CalAgent -.-> Gemini
        TaskAgent -.-> Gemini
    end
```

## 🔭 Observability & Tracing

In modern enterprise architectures, transparency is critical. CogniExec is equipped with **FAANG-grade JSON Structured Telemetry**. Each execution is stamped with a unique `trace_id` for deterministic debugging and observability indexing.

> Execution lifecycle tracking via `src.utils.telemetry.trace_execution`

---

## 🛠️ Stack Specifications

| Layer | Technology | Purpose |
|:--- |:--- |:--- |
| **Logic Runtime** | Python 3.10+ | High-performance sync/async execution |
| **Orchestration Mesh**| LangChain React / LangGraph | Decentralized state-machine routing |
| **LLM Inference** | Google Gemini Pro | Core reasoning engine |
| **Telemetry** | Native Python JSON logger | Distributed tracing & Observability |
| **Integrations** | Google Cloud / Notion APIs | External state persistence |
| **Validation** | Pydantic v2 | Strict schema typing and validation |

---

## 📦 Enterprise-Grade Deployment

### 1. Environment Priming
```bash
# Clone the repository
git clone https://github.com/Ismail-2001/CogniExec.git
cd CogniExec

# Spin up an isolated virtual environment
python -m venv venv
source venv/bin/activate
# Install necessary wheels
pip install -r requirements.txt
```

### 2. Provider IAM Configuration 
1. Provision a **Google Cloud Console** application and enable the Gmail & Calendar APIs.
2. Drop your `credentials.json` into the root-level `credentials/` directory.
3. Configure a **Notion Internal Integration** and share the target Database ID with the integration.

### 3. Encrypted Variables
Generate a `.env` in the root:
```env
GOOGLE_CLIENT_ID=<GCP_OAUTH_CLIENT_ID>
GOOGLE_CLIENT_SECRET=<GCP_OAUTH_CLIENT_SECRET>
NOTION_API_KEY=<NOTION_INTERNAL_RO_KEY>
NOTION_DATABASE_ID=<TARGET_DATABASE_ID>
GEMINI_API_KEY=<GOOGLE_STUDIO_LLM_KEY>
LOG_LEVEL=INFO
```

### 4. Initialization
Ignite the engine:
```bash
python -m src.main
```

## 🗺️ Vision Roadmap
- **v2.5:** Redis-based intermediate agent short-term memory mapping.
- **v3.0:** Asynchronous push notifications via WebSockets.
- **v4.0:** Voice-native real-time ingestion via Whisper V3.

<div align="center">
<b>Built for the Hyper-Productive. Powered by Intelligence.</b>
</div>
