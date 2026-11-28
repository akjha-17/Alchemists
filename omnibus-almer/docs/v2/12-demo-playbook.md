# 12 — Management Demo Playbook

**For:** the Omnibus team preparing the demo for senior leadership.
**Goal of the demo:** not "it's production-ready". The goal is: **"This works, it's the direction the organization is heading, here's how it scales, and here's how we'll prove the value."**

---

## 1. The one message

> We won the hackathon by showing a safe, cheap way to use AI across our software delivery lifecycle.
> Omnibus connects our delivery knowledge, lets scoped agents do real SDLC work for a fraction of the usual AI cost, and puts every agent action through policy and audit.
> Next, we plug it into the Microsoft AI stack the organization is investing in (Copilot Studio, Foundry/Odysseus) and prove the value on one LIMS program with measured results.

Everything in the demo should support one of three claims:

1. **Useful:** it does real work for many roles.
2. **Safe:** actions are governed and auditable.
3. **Scalable and aligned:** it plugs into the organization's platforms and grows program by program.

---

## 2. Before the demo: status on 28 Nov 2026

| Item | Status | What to do |
|---|---|---|
| Docker Desktop, Neo4j, OPA | Work once Docker Desktop is started (`docker start omnibus-neo4j omnibus-opa`) | Start Docker first on demo day |
| Knowledge graph data | Intact: 3,267 nodes, 27 audit records | Back up the volume before any experiments (§8) |
| Backend and frontend | Run locally (`uvicorn`, `npm run dev`) | See §8 |
| Python HTTPS through the corporate proxy | **Fixed:** `backend/.env` now points `SSL_CERT_FILE` at a CA bundle with the Zscaler and Qualys roots | Nothing; keep `backend/.certs/` |
| Azure DevOps PAT | **Valid** for `GroupSandbox` / `eLIMS-FGS` (it lives in `docker-compose.yml`) | Move it to `backend/.env` so it can't be committed by accident |
| **LLM** | **BROKEN.** The Azure OpenAI endpoint no longer exists (DNS fails), and the OpenAI key is valid but has **no credits** | **Must fix:** add OpenAI credits *or* get an Azure OpenAI deployment, then comment out the dead `AZURE_OPENAI_*` lines (the backend won't fall back while they're set) |

**Without a working LLM, every LLM agent shows its raw prompt instead of an answer.** Fix this first.

Run the preflight before every rehearsal and on demo day:

```powershell
cd omnibus-almer
.\backend\.venv\Scripts\python.exe scripts\demo_preflight.py
```

---

## 3. Storyline (25 minutes)

| Min | Section | What you show | What you say |
|---|---|---|---|
| 0–2 | **The problem** | Deck slide "Disconnected Knowledge. Delayed Decisions." | "Context is scattered across ten tools. AI assistants rebuild it on every request, which is expensive, and then act on our systems unchecked, which is risky." |
| 2–5 | **What we built** | Three-plane picture; the "Omnibus ALMer Flow" slide (Plan → Oracle → LLM → Sentinel) | "Our agents serve known SDLC processes, so the plan is in code and the model is used once, for judgment. That's why our runs cost hundreds of tokens, not tens of thousands." |
| 5–15 | **Live demo** | §4 click path | Narrate per step |
| 15–19 | **Who benefits and how they'd use it** | §5 table (one slide) | "Every level gets something, mostly inside tools they already use." |
| 19–22 | **How we'll measure it** | §6 (one slide) | "Here's what we measure today, and what the pilot will prove." |
| 22–25 | **Direction and ask** | §7 (two slides) | "Here's the path to an org platform, aligned with Copilot Studio, Foundry/Odysseus and the agent-security standards. Here's what we need." |

---

## 4. Live demo click path

Rehearse with the exact work items and PRs below. Keep the browser zoom at about 110%.

1. **Dashboard** (`/`): graph statistics show we hold a connected picture of a LIMS program: work items, code, tests, releases, incidents.
2. **Knowledge Graph** (`/graph`):
   - **Traceability** tab: pick `WI-108 Approve Test Results`. Show requirement → PR → commits → files and methods → tests → documents.
     - *Say:* "Questions that take hours across five tools are one click here."
   - **Testing** tab: coverage per work item.
     - *Say:* "The graph also shows gaps, like which requirements have no tests."
   - **GraphQL playground** button: run a `workItem` query.
     - *Say:* "This is how external AI, such as Copilot Studio or Foundry agents, consumes the same knowledge without knowing our database."
3. **Agents** (`/agents`): the agent network around the knowledge core.
   - Open **Prompt Engineer**, mode `implementation`, `WI-101`. It needs **no LLM**, so it's your safe first run.
     - *Say:* "Zero model tokens. The graph alone assembles everything a developer's AI coding assistant needs."
   - Open **Support Agent** with `INC-2026-003 MFA Challenge Not Enforced`. It shows similar incidents, related methods and flow metrics.
     - *Say:* "Faster root cause from connected history."
   - Optional: **Work Item Constructor**, mode `description`, with a short feature description. It creates a **real ADO work item**, but only if `ADO_PAT`, `ADO_ORG_URL` and `ADO_PROJECT` are in `backend/.env`; otherwise the local backend reports "SIMULATED". Have the ADO board open in a second tab and refresh.
4. **Live governance** (Dashboard → *Live Governance Demo* panel):
   1. Choose `PR-108` → **Run SecurityReviewer**: allowed.
   2. Click **Inject critical finding** → **Run SecurityReviewer** again: **denied by policy**.
   3. Click **Clear Injected** afterwards.

   *Say:* "Same agent, same code. The policy engine stopped the action because a critical vulnerability exists. Agents can't bypass this gate."
5. **Governance** (`/policies`):
   - **Actions** tab: each action type and the policy sets that apply.
   - **Policies** tab: owners such as "GSC Information Security" and whether each policy is mandatory.

   *Say:* "Security and architecture teams own their rules as code."
6. **Audit Trail** (`/logs`):
   - **Analytics** tab: runs per agent, tokens, allow/deny counts.
   - **Logs** tab: open the record you just created and show the exact query, prompt, model response, tokens, policy request and decision.

   *Say:* "Every AI action is explainable after the fact."

**Know before you click**

| Situation | What happens | What to do |
|---|---|---|
| Test Case Constructor | Always **denied**, with the confusing reason "Testing gate evaluation pending": the agent never sends the `coverage` value the policy checks (doc 02, finding H2) | Don't run it live, or apply the small fix in [13 §6](13-demo-environment-and-real-actions-plan.md#6-small-pre-demo-fixes-recommended) first |
| Release Planner | Always **denied**: "QA approval required before deployment" | Fine to show as a governance moment: "it won't publish a deployment plan without QA sign-off" |
| Live governance denial on the Security Reviewer | Blocks a `CREATE_BUG` action | If asked why a bug is blocked: "In the POC the security gate is attached to this action for illustration; in production the gate sits on deployment actions." |
| Work Item Constructor, `transcript` mode | Creates **every** parsed item in ADO directly, skipping Sentinel | Don't use it live until it goes through the dispatcher ([13 §6](13-demo-environment-and-real-actions-plan.md#6-small-pre-demo-fixes-recommended)) |
| LLM slow or failing | Output is the raw prompt with a note | Stay on the Prompt Engineer and the graph; show a recorded run |

---

## 5. Who benefits, and how they'd use it

| Level / role | What they get | How they'd use it (now → next) | Metric they'd care about |
|---|---|---|---|
| **Developer** | Implementation briefs from requirements, code, past bugs and tests; impact of a change | Omnibus app → **IDE assistant via MCP** (GitHub Copilot, Claude Code) | Time to start a work item; rework from missed requirements |
| **Tester / QA** | Draft test cases from acceptance criteria and changed code; coverage gaps | Omnibus app → test cases created in ADO | Time to draft tests; requirements without tests |
| **Business analyst / product owner** | Work items drafted from meeting notes or findings; sprint reports | Omnibus app → **Copilot Studio in Teams** | Time from meeting to ready backlog item |
| **Release manager** | Release notes and deployment plans from the actual changes | Omnibus app → ADO wiki pages | Release preparation hours |
| **Support / operations** | Incident investigation with similar incidents, flows and code | Omnibus app → ITSM (later) | Mean time to resolve (MTTR) |
| **Program / delivery lead** | Traceability and quality picture of the program; AI usage and cost | Omnibus dashboards | Coverage, cycle time, AI cost per program |
| **Architecture Office, InfoSec, SOC** | One control point for AI actions: policies as code, audit, kill switch | Governance and audit views → SIEM feed | Share of AI actions governed (target 100%); denied risky actions |
| **IT leadership / executives** | A reusable AI foundation across programs, aligned with Microsoft's stack | Quarterly scorecard | Hours saved, cost per run, adoption, incidents avoided |
| **Other teams' agents** (Copilot Studio, Foundry) | Our knowledge and governed actions as tools | **MCP tools / A2A** | Number of platforms and agents integrated |

---

## 6. Metrics: what we can show today, and what the pilot will prove

**Live today, from the Audit Trail and graph.** All of these are real numbers from the app:

| Metric | Where | How to read it |
|---|---|---|
| Agent runs per agent | Audit Trail → Analytics | Activity and adoption |
| **Tokens per run** | Audit Trail → Analytics | Cost per run = (input tokens × input price) + (output tokens × output price) for the model used |
| Allowed vs denied actions | Audit Trail → Analytics | Governance at work |
| Duration per run | Audit Trail → Logs | "Draft in seconds" |
| Traceability and test coverage | Knowledge Graph → Testing | Quality gaps found |

From the current audit log, LLM agents average roughly **250–670 input tokens per run**, and the Prompt Engineer uses **0**.

**The pilot will prove these, with a baseline measured before and after:**

| Value claim | Metric | How we measure |
|---|---|---|
| Faster drafting | Time from trigger to "Ready" for work items and test cases; share of drafts accepted with small edits | ADO timestamps plus edit tracking |
| Faster incident resolution | MTTR for incidents where the Support Agent was used vs not | ITSM data |
| Lower AI cost | Tokens per task: Omnibus agent vs an LLM-driven agent on the same tasks | Audit log, A/B test |
| Fewer wrong answers | Unsupported claims per output | Eval set scored by reviewers |
| Safer AI | Share of agent writes through Sentinel; red-team attacks that succeed | Audit log, red-team report |

**Do not present the deck's ~80–90% figures as facts.** Call them *targets* and point to this measurement plan. Leaders trust "here's how we'll prove it" more than unmeasured percentages.

---

## 7. The direction slides

**Slide A: Where we are**

- Working POC: knowledge graph, 9 agents, policy engine, audit trail, GraphQL API, real ADO actions.
- Honest about the gaps: demo data, demo-grade security, no identity integration yet.

**Slide B: Where we're going** (three moves, each tied to something the organization already invests in):

1. **Open up.** Oracle, Sentinel and our agents become MCP tools, usable from Copilot Studio, Foundry/Odysseus and developer IDEs; then A2A for agent-to-agent work.
2. **Make it real.** Mirror a LIMS program in Azure DevOps so agent actions show real effects, then ingest a real program automatically.
3. **Make it safe at scale.**
   - Agent identities (Entra Agent ID) and the API gateway (APIM).
   - Policy-as-code owned by Architecture and InfoSec.
   - A tamper-evident audit trail feeding Microsoft Sentinel.
   - A design mapped to the OWASP Agentic Top 10.

**Slide C: What we need**

- One LIMS program to pilot with.
- An approved Azure OpenAI deployment (via Odysseus).
- A small dedicated team (about 6–8 people in 2027).
- Review slots with the Architecture Office and InfoSec.

Show the phase timeline from [09](09-roadmap-and-delivery-plan.md) as one picture.

---

## 8. Demo-day runbook

```powershell
# 1. Start Docker Desktop, then the data services
docker start omnibus-neo4j omnibus-opa

# 2. Backend (terminal 1)
cd omnibus-almer\backend
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000

# 3. Frontend (terminal 2)
cd omnibus-almer\frontend
npm run dev            # http://localhost:5173

# 4. Preflight (terminal 3) - everything should be OK
cd omnibus-almer
.\backend\.venv\Scripts\python.exe scripts\demo_preflight.py
```

**Back up the graph before rehearsals that write data** (agent runs add audit records):

```powershell
docker stop omnibus-neo4j
docker run --rm -v omnibus-almer_neo4j_data:/data -v ${PWD}:/backup alpine tar czf /backup/neo4j-backup.tgz -C /data .
docker start omnibus-neo4j
```

**Checklist**

- [ ] Preflight green, especially **LLM usable**.
- [ ] Live Governance: injected findings cleared.
- [ ] ADO board open in a second tab (if showing real work item creation).
- [ ] A **screen recording of a full successful run** ready as backup.
- [ ] Notifications off; other apps closed; laptop on power.

---

## 9. Likely questions, with short answers

| Question | Answer |
|---|---|
| "Isn't this what Copilot Studio does?" | "Copilot Studio is the front door; we're the governed back end it calls. It doesn't hold our cross-tool delivery knowledge or enforce our action policies." |
| "What does it cost?" | "A few hundred tokens per agent run, a fraction of a cent on a small model. The hosting estimate gets re-based in the pilot." |
| "Is it secure?" | "Every action passes a policy gate and is audited. Production adds agent identities, user-level permissions and a tamper-evident audit trail, mapped to the OWASP Agentic Top 10." |
| "Could an AI do something harmful?" | "Actions are limited by type, volume and policy, high-impact ones need human approval, and production deployments stay human-only." |
| "Does our data leave the company?" | "In production, model calls go only to the organization's Azure OpenAI. The demo uses synthetic data." |
| "How fast can other programs use it?" | "After the pilot, onboarding a program is configuration plus connecting its ADO project; that's the Phase 4 test." |
| "What do you need from us?" | Slide C. |

---

## 10. Do and don't

| Do | Don't |
|---|---|
| Say "proof of concept moving to a platform" | Say "production-ready" |
| Show real numbers from the Audit Trail | Quote unmeasured percentages as facts |
| Name the organization's platforms (Copilot Studio, Foundry/Odysseus, Entra, APIM, Sentinel SIEM) | Dive into auth flows or Rego syntax |
| Admit known gaps and point to the plan | Demo transcript mode or the Test Case Constructor before their fixes |
| Say "**Omnibus** Sentinel" | Say just "Sentinel" (the SOC will think of Microsoft Sentinel) |
