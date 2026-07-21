# AI HealthAssistant Platform

AI HealthAssistant is a beginner-friendly [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/) demo. It answers patient and visitor questions about available doctors, appointment scheduling, hospital services, and patient guidelines, using Python function tools to look up real data instead of guessing.

## Features

- A single ADK agent with a clear `root_agent` entry point
- Four tools covering doctors, appointments, hospital services, and patient guidelines
- `Literal` type hints that constrain every tool argument to valid values
- Status-dict tool returns (`{"status": "success" | "error", ...}`) instead of raised exceptions
- An instruction prompt that asks a clarifying question when a request is ambiguous (e.g. asking for appointments without a specialty)

## Specialist Directory

| Name | Specialty | Room | Consultation Fee |
| --- | --- | --- | --- |
| Dr. Smith | Cardiology | 101 | $150 |
| Dr. Jones | Cardiology | 102 | $160 |
| Dr. Lee | Neurology | 201 | $200 |
| Dr. Patel | Neurology | 202 | $210 |
| Dr. Garcia | Pediatrics | 301 | $120 |
| Dr. Kim | Pediatrics | 302 | $130 |
| Dr. Wilson | Orthopedics | 401 | $180 |
| Dr. Taylor | Orthopedics | 402 | $190 |

## Project structure

```text
.
├── health_assistant/
│   ├── __init__.py
│   └── agent.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

Local credentials, virtual environments, Python caches, and ADK session data are excluded from Git.

## Prerequisites

Before you start, make sure you have the following. These are the minimum tools ADK needs to run an agent locally.

- **Python 3.10 or newer** — ADK is a Python framework, so you need a Python interpreter installed to run it at all. Check your version with `python3 --version`. If it's older than 3.10, install a newer Python from [python.org](https://www.python.org/downloads/) first.
- **A Google AI Studio API key or a configured Google Cloud project** — the agent's "brain" is a Gemini model, which runs on Google's servers, not on your laptop. You need credentials so your code is allowed to call that model. An [AI Studio](https://aistudio.google.com/) API key is the fastest option; a Vertex AI project is the alternative if your organization already uses Google Cloud.
- **Git** — used to download (clone) this project's code to your machine.

## Setup

Each step below explains *why* it exists, not just what to type, so you understand what's happening to your machine.

1. Clone the repository and enter its directory.

   ```bash
   git clone <your-repository-url>
   cd <repository-directory>
   ```

2. Create and activate a virtual environment.

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies.

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create your local environment file.

   macOS/Linux:

   ```bash
   cp .env.example .env
   ```

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

5. Edit `.env` and provide either your Google AI Studio API key or your Vertex AI project settings. Never commit this file.

## Run the agent

From the repository root, with the virtual environment active, run:

```bash
adk web
```

`adk web` is a command installed by the `google-adk` package. It scans the current directory for agent folders like `health_assistant/`, starts a local web server, and gives you a chat UI in the browser to talk to your agent. Open the printed URL (e.g., `http://localhost:8000`) in a browser and select `health_assistant` from the list of available agents. Stop the server anytime with `Ctrl+C`.

## Example prompts

Doctors:

- "Which pediatricians are available?"
- "Can you list all the doctors in Cardiology?"
- "What is Dr. Lee's consultation fee?"

Appointments:

- "Are there any appointments available for Neurology?"
- "When is Dr. Smith available next?"
- "I need an appointment." (the agent will ask which specialty you need)

Hospital Info:

- "What are the pharmacy hours?"
- "Where is the emergency room located?"

Patient Guidelines:

- "What do I need to bring for admission?"
- "What are the visiting hours for the ICU?"
- "What time is standard discharge?"

## How it works

[`health_assistant/agent.py`](health_assistant/agent.py) defines the healthcare data and four function tools:

- `list_specialists` lists all doctors or filters them by specialty.
- `check_appointments` returns available appointment dates and times for a specialty or doctor.
- `get_hospital_info` returns hours and contacts for pharmacy, lab, ER, and wards.
- `get_patient_guidelines` returns steps and rules for admission, discharge, visiting hours, and insurance.

The agent is instructed to ground every answer in tool output, never guess, and ask one clarifying question when a request is ambiguous.

## Extension ideas

- Replace the hardcoded data with a real medical database (PostgreSQL/MySQL).
- Add a `book_appointment` tool that actually creates an appointment in the system.
- Integrate an Electronic Health Record (EHR) lookup to check patient history.
- Explore ADK multi-agent systems, with an orchestrator delegating to specialist sub-agents (e.g., a dedicated billing agent and a dedicated scheduling agent).

## Security

Keep API keys and cloud credentials only in your local `.env` file or a secure secret manager. Never commit them to Git.
