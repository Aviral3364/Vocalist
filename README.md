# Vocalist: AI-Powered LinkedIn Ghostwriter

Vocalist is an agentic AI system built with FastAPI and the Google ADK (Agent Development Kit). It analyzes a user's linguistic style and autonomously drafts LinkedIn posts that perfectly mimic their tone and vocabulary.

## Infrastructure as Code (IaC)

This repository strictly adheres to Infrastructure as Code (IaC) principles. The complete Terraform configuration for deploying the system to Google Cloud is located in the `infra/` directory.

The Terraform scripts automatically provision:
- Google Cloud Run (API Gateway and Async Worker)
- Google Cloud Pub/Sub (Topic and Push Subscription)
- Google Cloud Firestore (Native Database)
- Google Secret Manager (OAuth Tokens)

### Deploying the Infrastructure
To provision the architecture, ensure you are authenticated with GCP, then run:

```bash
cd infra/
terraform init
terraform plan -var="project_id=YOUR_PROJECT_ID"
terraform apply -var="project_id=YOUR_PROJECT_ID"
```

## Agent CLI Usage

While Vocalist operates programmatically via the FastAPI `Coordinator`, you can (and should) use the Google ADK Command Line Interface (CLI) for local testing, prompt engineering, and debugging.

### Running Agents Interactively
You can spin up any individual agent in a local interactive terminal session using the ADK CLI.

To test the Drafter agent:
```bash
adk run app/agents/drafter.py
```
*This will open a chat prompt in your terminal. You can feed it topics and test the tool calling natively.*

To test the Critic agent:
```bash
adk run app/agents/critic.py
```

To test the Linguistic Analyzer utility:
```bash
adk run app/agents/utility.py
```

### Running the Evaluation Suite
We provide an LLM-as-a-Judge evaluation suite that automatically grades the Drafter against 10 diverse JSON test cases.

```bash
python tests/evaluate_agents.py
```
