# TIC-NOVATE 2.0 2026

## Idea Submission Form

### Idea Title (Explain your idea in one line):

Omnibus ALMer: An Agentic, Knowledge Graph–Driven Hub for End-to-End Application Lifecycle Management

### Idea Description (Briefly describe your idea/problem statement below. Why is this important or relevant to Eurofins?):

Application Lifecycle Management is fragmented across multiple tools (Azure DevOps - boards, repositories, pipelines, SonarQube, SharePoint, ELK-Grafana, BMC Helix, Octopus Deploy, CoPilots), forcing teams to constantly switch context with overloaded information in small teams and operate with incomplete, siloed information in large teams. This is especially challenging in complex, highly customized systems like LIMS, where multiple roles collaborate across development, testing, release, and operations.

Omnibus ALMer introduces a central intelligence layer built on a continuously evolving knowledge graph that unifies the entire lifecycle—linking code structure (modules, classes, database entities), commits, pull requests, work items, documentation (functional, SOPs, architecture), builds, releases, and production logs.

On top of this foundation, ALMer deploys AI agents embedded into key workflows:
1. Developers receive context-aware prompt generation and impact analysis, reducing regression risks
2. Pull requests are enhanced with AI-assisted reviews using work item intent, past defects, and code quality signals (SonarQube)
3. Testers get auto-generated test charters and regression updates aligned with code changes
4. Analysts and DevOps teams can generate documentation updates, release notes, and environment-specific deployment plans
5. Production logs are mapped to system flows to identify fragile or high-risk areas
6. A Security Agent integrates tools like Trivy to perform vulnerability scanning at PR stage (code, dependencies, IaC) and in runtime environments (containers, Kubernetes), proactively identifying CVEs, misconfigurations, and SBOM risks, and suggesting actionable fixes via prompts that can be used with Github Copilot.

ALMer does not replace existing tools - it connects and enhances them, acting as a unified, agent-driven layer across the lifecycle.

By transforming fragmented processes into a connected, intelligent ecosystem, ALMer improves developer productivity, reduces defects, enhances traceability (requirement → code → production), and establishes a reusable single source of truth that can power future AI agents, copilots, and LIMS-specific innovations across the organization.

### TIC-NOVATE Theme (Select the theme(s) that your idea belongs to):

* [ YES ] Transforming TIC Operations
* [ YES ] NextGen Security & Threat Management
* [ NO ] Optimising Strategic Growth for Eurofins
* [ YES ] Value Acceleration in Workplace Productivity for IT
* [ NO ] Transforming & Elevating Laboratory Productivity

### Target Audience (Who will benefit from this idea?):
* [ NO ] One Business Line
* [ NO ] Multiple Business Lines
* [ YES ] Across Eurofins

### Technologies Used (List the Technologies, Platforms, Hardware and Tools you plan to use for this project. For example, coding languages, frameworks, APIs, Azure etc.):

Python (FastAPI), C# (dotnet, ASP.NET Core), Angular, React, Neo4J Aura, Azure Cosmos DB, Docker, Docker Compose, Kubernetes, Helm, Azure Kubernetes Services, Azure Open AI, Azure AI Foundry, Azure Document Intelligence,  Vercel, Railway, Azure DevOps, SonarQube, Trivy, SharePoint, ELK-Stack, Grafana, BMC Helix