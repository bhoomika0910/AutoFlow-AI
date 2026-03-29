# AutoFlow AI 🚀

### Autonomous Multi-Agent Workflow System for Enterprise Processes

## 📌 Problem

Enterprise workflows like employee onboarding involve multiple manual steps, delays, and human errors. These inefficiencies lead to increased operational cost and poor employee experience.

## 💡 Solution

AutoFlow AI is a multi-agent system that autonomously executes an end-to-end onboarding workflow. It detects failures, self-corrects errors, and maintains a complete audit trail of every decision.

## 🧠 How It Works

The system uses multiple agents:

* Orchestrator Agent → Controls workflow
* Data Agent → Validates input
* Execution Agent → Performs tasks
* Verification Agent → Checks completion
* Audit Agent → Logs all actions

## 🔄 Workflow

1. User inputs employee details
2. System validates data
3. Generates employee ID
4. Assigns resources (email, laptop)
5. Verifies completion
6. Logs all actions

## ⚙️ Tech Stack

* Python + FastAPI
* HTML, CSS, JavaScript
* JSON-based logging

## 🚨 Key Features

* Autonomous execution
* Error detection & retry
* Self-correction (e.g., missing email)
* Full audit trail

## ▶️ How to Run

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Open browser:
http://127.0.0.1:8000

## 📊 Example Output

* Employee onboarded successfully
* Logs show each step taken

## 👩‍💻 Author

Bhoomika Agarwal

---

*"From manual workflows to autonomous execution."*
