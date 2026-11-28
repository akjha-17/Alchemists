# 13 — Demo Environment, Real Agent Actions and MCP Wrappers (plan)

**For:** the Omnibus team. **Status:** plan for discussion, 28 Nov 2026.
**Ground rule:** nothing here changes authentication in the app. PATs are accepted for the demo environment, and every shortcut is listed in [14](14-production-readiness-change-plan.md) for later.

## 1. What we want to show

Today, agent outputs are Markdown on a screen. The goal is to show **real effects**:

- a work item appears on an Azure DevOps board;
- a comment lands on a pull request;
- test cases are linked to a backlog item;
- release notes become a wiki page;
- a pipeline run is allowed in dev and denied for prod.

Each effect traces back to the same synthetic LIMS program that's in the graph.

## 2. Feasibility verdict

The graph holds: 3 iterations, 13 user stories, 8 bugs, 6 documents (37 sections), 1 repo (25 files, 20 classes, 41 methods, 8 DB tables, 13 xUnit tests), 21 commits, 21 completed PRs, 18 test cases in 3 suites, 4 pipelines, 6 artifacts, 3 releases, 2 environments, 4 incidents and 16 runtime flows.

| Item | Ease | Can dates match the graph? | Free? | Approach |
|---|---|---|---|---|
| Area paths | Easy | n/a | Yes | Classification nodes API |
| Iterations | Easy | **Yes, exactly** | Yes | Classification nodes API with `startDate`/`finishDate`; add them to the team |
| 13 stories → PBIs, 8 bugs | Easy | Partly. The graph stores no dates for these, so align them to their iteration. Created/closed dates can only be set with `bypassRules` (an org admin can; verify on the first item). | Yes | Work items API; tag each with its seed ID (`seed:WI-101`) |
| Work item ↔ PR ↔ commit links | Easy | n/a | Yes | Relations API (artifact links) |
| 6 documents → wiki | Easy | Yes, if done as a **code wiki** (Markdown in the repo, committed with historical dates) | Yes | One page per document, sections as headings |
| Repo skeleton from the code graph | Medium | — | Yes | Generator: one C# file per `File`, classes and methods per graph, leaf methods `throw new NotImplementedException()`; 1–2 classes fully implemented |
| 21 commits | Medium | **Yes, exactly** (`GIT_AUTHOR_DATE` / `GIT_COMMITTER_DATE`) | Yes | Replay commits in timestamp order touching the files each commit `MODIFIES` |
| 21 completed PRs | Medium | **No.** PR dates are set by the server. | Yes | Represent historical PRs as merge commits named "Merged PR 108: …" (historical dates), and create 1–2 **live, active PRs** for the reviewer agents |
| 18 test cases, 3 suites | Medium / **licence issue** | n/a | **Partly.** Test plans and suites need *Basic + Test Plans* or a Visual Studio subscription. Test Case work items may work with Basic; verify. | Create Test Case work items linked "Tested By"; add plans and suites only if licensed |
| 4 pipelines | Easy to define | **No:** runs happen now | Hosted minutes for new orgs must be **requested** (form, 2–3+ business days); a **self-hosted agent** on your laptop is free and available immediately | YAML in repo; `dotnet build` / `dotnet test` (no VSBuild/VSTest needed for an SDK-style .NET 8 project) |
| 2 environments, 3 releases | Easy | No (runs are "now") | Yes | ADO Environments "Production US" / "Production EU"; releases as pipeline runs plus git tags `release/2026.x` |
| Artifacts (JFrog) | Skip or substitute | — | Azure Artifacts (2 GiB) or pipeline artifacts | Not needed for the agent stories |
| Security findings | Medium | No | Yes | §3.4 |
| Incidents, flows (BMC, logs) | **Leave in Neo4j** | — | — | As you suggested |

**Bottom line:** very doable. The parts that can't be backdated (PRs, pipeline runs) don't matter for the agent stories.

## 3. Setup decisions (my recommendations)

### 3.1 Where to host it
1. **First choice:** ask for a dedicated project (e.g., `Omnibus-Demo-LIMS`) in the **`GroupSandbox`** organization your PAT already works with. You inherit the org's licences (possibly Test Plans), pipeline capacity and corporate sign-in, and you avoid personal accounts. **Don't replay into `eLIMS-FGS`**; keep demo data separate.
2. **Fallback:** a new free Azure DevOps organization (5 Basic users free). Use synthetic data only.

### 3.2 Process
Create the project with the **Scrum** process. The code already maps "User Story" to *Product Backlog Item*, which is the Scrum type.

### 3.3 Build agent
A **self-hosted agent** on your laptop: free, unlimited minutes, available today. It can also reach a SonarQube running in local Docker, which Microsoft-hosted agents can't. Request the free hosted grant in parallel if you want cloud runs later.

### 3.4 Security findings: Trivy first, SonarQube optional
- **Trivy (easiest real finding):** add one outdated NuGet package with a known CVE to the skeleton (pick it when building; Trivy's database decides). Run `trivy fs` in the pipeline and publish SARIF. No server needed.
- **SonarQube Community Build (code-level story):** run it in Docker locally and use SonarScanner for .NET in the pipeline (self-hosted agent) or locally.
  - Community Build **does not include taint analysis**, so it won't flag SQL injection.
  - Plant *pattern-based* issues it does catch: a hard-coded credential, MD5 password hashing, and disabled TLS certificate validation. Confirm the exact rules after the first scan.
  - MD5 hashing matches a security story already in the seed data.
- **Ingest findings into the graph** (small script calling the SonarQube Web API or reading the Trivy SARIF): create `SecurityFinding` nodes linked to `Method`, `File` or `Package`. Then the Security Reviewer and the Work Item Constructor's `security_issue` mode work on **real** findings instead of the "inject" button. The live graph currently has **zero** findings.

## 4. The replay tool (design)

`omnibus-almer/tools/ado_replay/`, a Python script with five commands:

| Command | What it does |
|---|---|
| `plan` | Reads the graph (source of truth) and prints what it would create |
| `apply` | Creates everything in order: areas → iterations → wiki → repo and commits → PBIs and bugs → links → test cases → pipelines and environments |
| `writeback` | Stores `ado_id` and `ado_url` on each Neo4j node, so the app and agents link to and act on real items |
| `verify` | Compares counts and links between the graph and ADO |
| `teardown` | Deletes the demo project (or reports what to delete) so you can start over |

Design rules:

- **Idempotent:** every created object carries its seed ID (tag or field), so re-running updates rather than duplicates.
- **Mapping table:** seed ID ↔ ADO ID, stored in Neo4j by `writeback` and in a local JSON file.
- **PAT and org URL read from `backend/.env`**, never from tracked files.
- **Back up the Neo4j volume** before `writeback` ([12 §8](12-demo-playbook.md#8-demo-day-runbook)).

> `writeback` matters because agents currently pass seed IDs such as `PR-108`. To comment on a real PR, the action needs the real ADO PR number, read from the node's `ado_id`.

## 5. Making Sentinel actions real (keeping the Actions concept)

Each `ActionType` keeps its name and its OPA check. Only the handler changes from "store in Neo4j" to "do it in ADO, and also store it in Neo4j", so the app still shows everything.

| Action | Agent | Real effect | ADO API |
|---|---|---|---|
| `CREATE_WORK_ITEM` | Work Item Constructor | PBI on the board (**already works**) | Work items |
| `CREATE_BUG` | Security Reviewer; Work Item Constructor (`security_issue`) | Bug linked to the PR or finding | Work items + relations |
| `ADD_PR_COMMENT` | Functional and Security Reviewers | Comment thread on a **live** PR (**already works**, needs the real PR ID) | Git PR threads |
| `STORE_TEST_PLAN` | Test Case Constructor | Test Case work items linked "Tested By" to the PBI (+ suite if licensed) | Work items (+ test plans) |
| `STORE_PROMPT` | Prompt Engineer | "Implementation brief" comment on the work item | Work item comments |
| `STORE_RELEASE_NOTES`, `STORE_SPRINT_REPORT` | Documentor | Wiki pages `/Release Notes/<iteration>`, `/Sprint Reports/<iteration>` | Wiki pages |
| `STORE_DEPLOYMENT_PLAN` | Release Planner | Wiki page `/Deployment Plans/<release>` (only once QA approval is a real fact) | Wiki pages |
| `STORE_ANALYSIS` | Log Analyzer, dynamic agents | Wiki page `/Operations Analysis/<date>` | Wiki pages |
| `STORE_INVESTIGATION` | Support Agent | Stays internal (no ITSM) | — |
| **New:** `TRIGGER_PIPELINE` | Release Planner | Queues a pipeline run. Policy **allows dev, denies Production** without approval: the best governance moment in the demo. | Pipelines runs |

Implementation: one handler per action in `integrations/azure_devops.py` (or a new `integrations/ado_actions.py`), called from `ActionDispatcher._execute_external`, which already exists. Add the `STORE_*` types to the external route.

## 6. Small pre-demo fixes (recommended)

None of these touch auth. Each takes under about an hour, except the first.

| # | Fix | Why it matters for the demo | Size |
|---|---|---|---|
| 1 | **Restore an LLM**: add OpenAI credits *or* get an Azure OpenAI deployment; comment out the dead `AZURE_OPENAI_*` lines | Without it, every LLM agent shows its raw prompt | Config |
| 2 | Make `LLMService` always create the OpenAI client when a key exists (one condition in `core/llm_service.py`) | Fallback works even if the Azure config is broken | 1 line |
| 3 | Move `ADO_PAT`, `ADO_ORG_URL` and `ADO_PROJECT` from `docker-compose.yml` to `backend/.env` | No accidental commit of the PAT; real ADO writes also work when running locally | Config |
| 4 | Test Case Constructor sends `coverage`, computed from the graph (share of the work item's methods that have tests) | Currently always denied with "evaluation pending"; this turns it into a meaningful allow or deny | Small |
| 5 | Route Work Item Constructor `transcript` mode through the dispatcher, one action per item, capped at 10 per run | Keeps the "every action goes through Sentinel" claim true and stops unbounded creation | Small |
| 6 | Optional: map `CREATE_BUG` to `omnibus/actions` and give the Security Reviewer's critical path a gate on a deployment-type action | Avoids the "why is filing a bug blocked?" question | Small |

## 7. MCP wrappers (Oracle, Sentinel and ALMer agents as tools)

**Yes to all three, including ALMer.** Agents-as-tools is the cleanest way to keep your design and gain interoperability. An LLM-driven assistant decides *when* to delegate; your BaseAgent does the scoped task with one focused model call. You keep the token efficiency and the governance.

**How:**

- Use the official MCP Python SDK (v1.x, pinned).
- Mount its Streamable HTTP app inside the existing FastAPI app (`/mcp/oracle`, `/mcp/sentinel`, `/mcp/almer`), with session managers started in the FastAPI lifespan, a documented pattern.
- Tools call the **same internal functions** as the REST API, so OPA checks and audit records still happen; MCP calls appear in the Audit Trail.
- No auth on these endpoints, **local demo only** (listed in doc 14).

| Server | Tools |
|---|---|
| **Oracle** (read) | `get_work_item_context(work_item_id)`, `trace_requirement(work_item_id)`, `list_work_items(iteration?)`, `find_similar_incidents(incident_id)`, `get_flow_health(environment?)`, `get_test_coverage()`, `query_graphql(query)` (keeps the GraphQL story: MCP is the door, GraphQL the language) |
| **Sentinel** (governed actions) | `list_actions()`, `request_action(agent_name, action_type, payload)` (same path as `/api/actions/execute`), `get_audit_record(record_id)` |
| **ALMer** (agents as tools) | One tool per agent with the same inputs as its screen today: `run_prompt_engineer`, `run_test_case_constructor`, `run_functional_reviewer`, `run_security_reviewer`, `run_documentor`, `run_release_planner`, `run_log_analyzer`, `run_support_agent`, `run_work_item_constructor` |

**Demo:** in VS Code, add the local MCP servers to GitHub Copilot agent mode (or any MCP client) and ask:

> "Trace WI-108, then have Omnibus draft test cases for it."

The assistant calls `trace_requirement`, then `run_test_case_constructor`. The run appears in the Omnibus Audit Trail, with the policy decision. This works on `localhost`, with no tunnel and no exposure.

**Copilot Studio and Foundry** need a reachable HTTPS endpoint with authentication. Present that as the next step (it needs a deployment or a dev tunnel approved by InfoSec, plus an Entra-protected endpoint). Don't improvise it for this demo.

**A2A** also works with BaseAgent: A2A only defines the interface. You wrap `agent.execute()` in an A2A executor and publish one Agent Card listing each agent as a skill. It's worth doing after MCP; it has less demo value right now because Copilot Studio and Foundry integrate via MCP first.

## 8. Plan and effort

Estimates assume one of you pairing with me.

| # | Step | Effort | Depends on |
|---|---|---|---|
| 0 | Restore LLM access (§6 #1) | 1 hour (+ any approval time) | — |
| 1 | Small pre-demo fixes (§6 #2–#6) | ½ day | — |
| 2 | MCP wrappers for Oracle, Sentinel and ALMer, plus the VS Code demo | 1½–2 days | 0 |
| 3 | ADO target (GroupSandbox project or free org), Scrum, PAT, self-hosted agent | ½ day (+2–3 days only if requesting hosted minutes) | — |
| 4 | Replay boards: areas, dated iterations, 13 PBIs, 8 bugs, links, tags | 1 day | 3 |
| 5 | Wiki: 6 documents | ½ day | 3 |
| 6 | Code skeleton generator plus 1–2 real classes with planted issues | 1–1½ days | 3 |
| 7 | Commit history with original dates, plus 1–2 live PRs | 1 day | 6 |
| 8 | 4 pipelines, environments, first runs | ½–1 day | 3, 6 |
| 9 | Trivy (then optionally SonarQube) and ingest findings into the graph | 1–1½ days | 8 |
| 10 | `writeback` of ADO IDs and URLs, plus "Open in ADO" links in the UI | ½ day | 4–7 |
| 11 | Real action handlers (§5) | 1–1½ days | 10 |
| 12 | Rehearsal and backup recording | ½–1 day | all |

- **Everything:** about 9–12 working days.
- **If the demo is within a week:** steps 0, 1, 2. That gives a working app plus a live interoperability story.
- **If you have about two weeks:** add 3, 4, 5, 10 and the wiki, work item and comment handlers from 11. That gives real ADO effects.

## 9. Gotchas

- **Corporate TLS inspection:** Python needed the CA bundle (now in `backend/.certs/`). New scripts must load `backend/.env` the same way, or set `SSL_CERT_FILE`. `git` and the `dotnet` CLI use the Windows certificate store and should be fine.
- **Dates:** PR and pipeline-run dates can't be backdated; created/closed dates on work items need `bypassRules`.
- **Test plans** are licence-gated (§2).
- **Hosted pipeline minutes** for new orgs need a request; use a self-hosted agent.
- **SonarQube Community** has no taint analysis; plant pattern-based issues.
- **IDs:** after `writeback`, agents must use `ado_id` for real actions; seed IDs stay as tags and labels.
- **Rate limits** are no concern at this volume (about 150 objects).
- **Back up Neo4j** before any writeback or agent rehearsal.

## 10. Decisions needed from you

1. **Demo date.** This decides which slice from §8 we build.
2. **ADO target:** a project in `GroupSandbox` (preferred) or a new free org?
3. **LLM:** add OpenAI credits now, or get an Azure OpenAI deployment through Odysseus? Both are possible: credits for the demo, Azure for anything after.
4. **Security scanner:** Trivy only, or Trivy plus SonarQube?
5. **Which actions become real** for the demo (§5)?
