MediFix: AI-Powered Predictive Maintenance System
Overview
MediFix is an intelligent command center designed to simulate the monitoring of high-value medical equipment (like MRI Machines and CT Scanners). It utilizes Generative AI (Google Gemini) to analyze complex error logs in real-time and provide actionable repair steps for field engineers.

The Problem: In healthcare, equipment downtime leads to patient delays and revenue loss.
The Solution: An automated system that reduces diagnostic time by 90% using Large Language Models (LLMs) to interpret technical logs.

Key Features

1. AI-Powered Diagnostics (RAG)
Integrated Google Gemini 2.0 (Flash-Lite) to interpret technical error codes and generate step-by-step "Field Repair Plans" instantly.

2. Robust Offline Fallback Mode (Fail-Safe)
Engineered a simulation mode that automatically kicks in if the API quota is exceeded or internet connectivity is lost. This ensures the dashboard remains 100% operational for demos, simulating AI responses based on historical data patterns.

3. Real-Time Telemetry Tracking
Uses a SQL Backend (SQLite) to manage device logs, monitoring critical metrics like:
- Temperature (°C)
- Helium Levels (%)
- Pressure (PSI)

4. Critical Alert System
Automatically highlights machines in Critical status, allowing engineers to prioritize high-risk failures immediately.

Tech Stack
* Frontend: Streamlit (Python)
* AI Engine: Google Gemini API (LLM)
* Database: SQLite
* Data Processing: Pandas
* Version Control: Git & GitHub
