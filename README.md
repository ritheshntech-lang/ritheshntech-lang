# Rithesh N

**I build AI workflows that can explain their answers and recover when integrations fail.**

I work with APIs, webhooks, and business tools. My focus is applied AI, backend integrations, and reliable delivery.

[Selected work](#selected-work) · [Portfolio](https://ritheshntech-lang.github.io/RITHESH/) · [Résumé](https://ritheshntech-lang.github.io/RITHESH/resume.html) · [LinkedIn](https://www.linkedin.com/in/rithesh-tech/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="cards/header-dark.svg">
  <img src="cards/header-light.svg" width="760" alt="Rithesh N’s original portrait beside the words: From first answer to reliable delivery">
</picture>

[Latest lab: persistent diagnostic review budget](https://github.com/ritheshntech-lang/ai-security-ops-journal/blob/main/labs/ai-security/persistent-review-budget.md) · 19 local synthetic tests passed; exact replay preserves one receipt after reopening, concurrent requests accept only one final slot, and failed transactions roll back. No real remediation, production authentication or LangGraph integration.

## Selected work

Start with the **Webhook Gateway** if you want to see failure recovery, or the **Support Engineer Copilot** if you want to see how I evaluate an AI system. The WhatsApp export is separate from these AI-assisted labs.

### 01 / Reliable Webhook Gateway

<a href="https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/webhook-gateway"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/project-gateway-dark.svg"><img src="cards/project-gateway-light.svg" width="760" alt="Webhook event goes to a durable store, then through a retry worker to a mock CRM"></picture></a>

- **For integration teams:** Keep enquiries from disappearing or being handled twice when a downstream system is unavailable.
- **How it works:** A FastAPI endpoint accepts signed events. SQLite or PostgreSQL stores them before a worker attempts delivery. The receiving system uses the event ID to suppress repeats.
- **Verified in an AI-assisted lab:** A simulated outage and a duplicate submission produced one mock CRM record after two delivery attempts. No live CRM was used.
- [Code and runnable demo](https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/webhook-gateway)

### 02 / Support Engineer Copilot

<a href="https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/support-copilot"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/project-copilot-dark.svg"><img src="cards/project-copilot-light.svg" width="760" alt="A support question goes through retrieval and an evidence check before a cited answer or handoff"></picture></a>

- **For support teams:** Find the right runbook without guessing when the documentation is incomplete.
- **How it works:** FastAPI, pgvector, and LangGraph compare vector and hybrid retrieval, then return a cited excerpt or a handoff state.
- **Verified in an AI-assisted lab:** On a 22-question synthetic development set, the hybrid version made 22 correct answer-or-handoff decisions versus 20 for the baseline. The gain came from the answer decision, not better top-ranked retrieval. A separate 20-question synthetic check then exposed weaker results on paraphrases and near misses. No real support tickets are created.
- [Code and evaluation](https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/support-copilot)

### 03 / WhatsApp AI Assistant

<a href="https://github.com/ritheshntech-lang/Whatsapp-Agent-Community-"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/project-whatsapp-dark.svg"><img src="cards/project-whatsapp-light.svg" width="760" alt="A WhatsApp message triggers n8n, which reads Google Docs and drafts a response with an activity log"></picture></a>

- **For small support teams:** Answer repeat questions from a document the team already maintains.
- **How it works:** An n8n workflow takes a WhatsApp message, reads a Google Docs knowledge base, prepares a reply with Groq, and includes a Google Sheets logging step.
- **Available to review:** Public workflow export. It requires account configuration and credentials; no live service is linked.
- [Workflow and documentation](https://github.com/ritheshntech-lang/Whatsapp-Agent-Community-)

### 04 / Secure Release Pipeline

<a href="https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/secure-release"><picture><source media="(prefers-color-scheme: dark)" srcset="cards/project-release-dark.svg"><img src="cards/project-release-light.svg" width="760" alt="A release candidate passes through a health gate; on failure the stable version remains active"></picture></a>

- **For platform teams:** Catch an unhealthy release before it replaces a working service.
- **How it works:** The repository provides GitHub Actions, Docker, Trivy, Helm and Argo CD templates, alongside a local health-gate simulation.
- **Verified in an AI-assisted lab:** The candidate returned HTTP 503 and was blocked; the stable version still returned 200. Helm lint and rendering passed. No image scan, Kubernetes deployment, or cluster rollback was verified.
- [Code and release rehearsal](https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds/secure-release)

[All eight labs](https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds) · [Verification and limits](https://github.com/ritheshntech-lang/RITHESH/blob/main/portfolio-builds/VERIFICATION.md)

## Beyond the code

I got interested in software through networking and the question of what happens when systems stop talking to each other. That still shapes what I build: I like tracing a request from the first message to the record or decision it produces. At aiTek Pulz LLP, that has meant working on n8n integrations and designing conversation flows for customer enquiries and handoffs.

My goal is to build AI-assisted tools that people can understand, operate, and improve after the first demo. My next area of focus is testing recovery paths and evaluating retrieval on new questions, not just tuning a demo until it passes.

## How I work

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/approach-dark.svg"><img src="cards/approach-light.svg" width="760" alt="Start with the user’s problem; connect the systems; check the evidence; design for recovery"></picture>

1. **Start with the person.** Trace what someone is trying to do before choosing a model or a tool.
2. **Make the handoff explicit.** Define what each service receives, returns, and records.
3. **Verify what the system says.** Check a source citation, a test result, or a concrete record.
4. **Rehearse failure.** Duplicate the event or take the dependency offline. Inspect what happens next.

## Capabilities and tools

- **Automation and integrations:** Connect business systems and handle events with n8n, REST APIs and webhooks. Demonstrated in workflow and integration projects.
- **Backend and data:** Build and test Python APIs; work with FastAPI, SQL, PostgreSQL and SQLite in projects and labs.
- **Applied AI:** Build local document Q&A with LangChain, FAISS and Ollama; explore retrieval, handoffs and evaluation in AI-assisted LangGraph and pgvector labs.
- **Delivery and infrastructure:** Linux, Docker, GitHub Actions and Kubernetes are part of my DevOps focus. Helm has been exercised in a local lab; cloud infrastructure and GitOps tools are technical familiarity, not a claim of production cluster ownership.
- **Security and product design:** My networking background informs how I think about permissions, credentials and debugging. I also design conversation flows and human handoffs. Third-party networking coursework is not a Cisco certification.

## Journey

- **2021–2024 ·** Bachelor of Computer Applications, Dr. M.G.R. Chockalingam Arts College.
- **Independent work ·** Web applications, API integrations and workflow automation.
- **Since June 2026 ·** AI automation work at aiTek Pulz LLP, including workflows for business enquiries and conversation design for the Clara website assistant.
- **Now ·** Strengthening the links between backend engineering, applied AI and reliable delivery.

## Public GitHub activity

The cards use GitHub data, with the last successful snapshot date on each. Language share measures bytes in eligible public repositories, not personal proficiency. [See GitHub’s activity view](https://github.com/ritheshntech-lang?tab=overview).

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/stats-dark.svg"><img src="cards/stats-light.svg" width="760" alt="Public repository and contribution statistics with a snapshot date"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/languages-dark.svg"><img src="cards/languages-light.svg" width="760" alt="Language bytes across owned non-fork public repositories with a snapshot date"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="cards/streak-dark.svg"><img src="cards/streak-light.svg" width="760" alt="Public GitHub contribution calendar and longest streak with a snapshot date"></picture>

## Collaborate

I’m interested in AI automation, backend integrations, and platform work where I can help move a useful workflow from a prototype to something a team can operate. [Connect on LinkedIn](https://www.linkedin.com/in/rithesh-tech/) or [browse my portfolio](https://ritheshntech-lang.github.io/RITHESH/).

**Good software should tell you what happened and give you a way back when it fails.**
