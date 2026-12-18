# simulator_agent

**Build one agent. Ship it properly. Learn what production really takes.**

simulator_agent is a hands-on simulator that takes anyone from sign-in to a live, production-grade AI agent on AWS, end to end. You build a simple agent, then deploy it reliably, safely, securely and at scale, guided step by step by the simulator instead of a human mentor.

> **Status: early development.** The repo currently holds the first seed agent (see [What's here today](#whats-here-today)). The simulator itself is on the [roadmap](#roadmap), and nothing under that heading is built yet.

---

## Why this exists

Most people learn agents by building many of them locally: a notebook here, a demo there. Those demos work on a laptop and teach very little about what happens when real users, real failures and real costs show up.

Our principle:

> **One simple agent, deployed reliably, safely, securely and at scale, teaches more than 100 agents running on a laptop.**

The simulator is designed to replace the mentor. Anyone who finishes it should leave with real production knowledge of how agents behave in the real world, not just how to call a model.

## Who it's for

- Engineers and data practitioners who can write some Python but have never run an agent in production.
- Career switchers who want a credible, end-to-end project, not a pile of tutorials.
- Teams who want a shared, repeatable way to onboard people to agent engineering on AWS.

## What you'll learn

The agent is deliberately simple. The depth is in everything around it.

| Area | The question the simulator answers |
|---|---|
| **Reliability** | What happens when the model times out, rate-limits or returns garbage? How do you retry, validate and degrade gracefully? |
| **Safety** | How do you keep an agent inside its job? Guardrails, input and output checks, and what "done correctly" means (for example, enforcing an exact output rule in code instead of hoping the prompt works). |
| **Security** | Where do secrets live? Who and what can the agent access? Least-privilege IAM, no keys in code, safe handling of user input. |
| **Scale** | How does it behave under many concurrent users? Statelessness, concurrency, cost and latency limits. |
| **Observability** | How do you know it's working? Logs, traces, metrics, and evaluating output quality over time. |
| **Delivery** | How does a change get from your laptop to production safely? Infrastructure as code, CI/CD, environments, rollbacks. |

## How it will work

1. **Sign in.** Create a learner workspace.
2. **Build.** Create a simple agent from a guided starting point.
3. **Harden.** Add the reliability, safety and security controls, with the simulator explaining why each one matters.
4. **Deploy.** Ship the agent to AWS through a real pipeline.
5. **Operate.** Watch it run, break it on purpose, and fix it.

Each stage is checked, so you move on only after demonstrating the concept, not after reading about it.

## What's here today

| File | Purpose |
|---|---|
| `simple_essay.py` | The seed agent: a LangChain agent on Gemini that writes a 20-word micro-essay on any topic. |
| `agent.py` | Placeholder for the LangGraph agent (not written yet). |
| `requirements.txt` | Pinned Python dependencies. |
| `.gitignore` | Keeps `.env` and virtual environments out of git. |

The micro-essay agent is intentionally tiny. It is the first subject the simulator will take through the full production journey.

## Quick start (seed agent)

**Requirements:** Python 3.10+ and a Google AI (Gemini) API key.

```bash
# 1. Clone and enter the repo
git clone https://github.com/parimdb/simulator_agent.git
cd simulator_agent

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API key (never commit this file)
echo "GOOGLE_API_KEY=your-key-here" > .env

# 5. Run it
python simple_essay.py
```

You'll be prompted for a topic and get back a 20-word essay.

## Roadmap

- [ ] **Foundation:** README, `.env.example`, UTF-8 `requirements.txt`, tests
- [ ] **Agent v1:** LangGraph agent in `agent.py` that checks its own output (exactly 20 words) and retries
- [ ] **Containerise:** Dockerfile, run the same way everywhere
- [ ] **Infrastructure as code:** reproducible AWS environment (networking, compute, IAM)
- [ ] **Secrets and security:** managed secrets, least-privilege roles
- [ ] **Pipeline:** automated test and deploy on every pull request and merge
- [ ] **Observability:** logs, traces, metrics and cost tracking
- [ ] **Scale and failure testing:** load tests and deliberate fault injection
- [ ] **Simulator layer:** sign-in, guided stages and automatic checks that replace the mentor

*This list will change as we learn. The order reflects the principle above: get one agent production-ready before adding anything else.*

## Contributing

This project is built by a mentor and mentee working together, and the process is part of the lesson.

- Work on a branch and open a **pull request**. Nobody commits straight to `main`.
- Every pull request needs a review and **explicit approval before merging**.
- Keep changes small and explain *why*, not just what.
- Never commit secrets. `.env` is git-ignored, and any key that leaks must be rotated immediately.

## Maintainers

- [@ashwinberyl](https://github.com/ashwinberyl)
- [@parimdb](https://github.com/parimdb)
