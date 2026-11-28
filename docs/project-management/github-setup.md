# GitHub collaboration setup plan

## Target

- Organization: `NIDPS-Team` (private project; confirm name availability and owner authorization).
- Repository: `NIDPS`, private, with the current repository contents.
- Project: `NIDPS Development`, repository-linked board.
- Teams: `AI Team` and `Network Team`, each with Write access; all eight members need repository access. Project leader is an organization owner or suitably authorized administrator.

The repository already exists at `pola-moukhtar/Graduation_Project` under a personal account. The local scaffold was committed and pushed to its `main` branch. Its current visibility and settings were not confirmed. No organization, team, GitHub Project, issue, label, milestone, invitation, or repository setting was created or changed: GitHub CLI (`gh`) is unavailable, no GitHub management connector is available, and browser automation could not establish the current page safely. Organization creation and membership require an authorized human owner. Use the existing repository as the initial target unless the owner decides to create `NIDPS-Team` and transfer it.

## Project board

Create a board view with a single-select `Status` field in this order: Backlog, Todo, In Progress, Review, Done. Suggested views:

| View | Filter/grouping suggestion |
|---|---|
| All Tasks | All repository issues; group by Status |
| AI Team | `team:ai`; group by Status |
| Network Team | `team:network`; group by Status |
| Integration | `integration` or `team:all`; group by Status |
| High Priority | `priority:high`; group by Status |
| Milestones | Group by milestone; show all statuses |

Project views and fields are user-interface features and should be confirmed in the target GitHub plan/account when created.

## Labels

Create only labels not already present. Use these suggested hex colors consistently and retain the exact lowercase names:

| Label | Color | Description |
|---|---|---|
| `team:ai` | `1D76DB` | AI Team work |
| `team:network` | `0E8A16` | Network Team work |
| `team:all` | `5319E7` | Joint or shared work |
| `dataset:cicids` | `FBCA04` | CICIDS2017 dataset work |
| `dataset:zeek` | `D4C5F9` | Zeek dataset work |
| `dataset:shared` | `C2E0C6` | Cross-dataset work |
| `research` | `0075CA` | Research or investigation |
| `implementation` | `1D76DB` | Implementation work |
| `documentation` | `0E8A16` | Documentation work |
| `testing` | `BFD4F2` | Testing or validation |
| `integration` | `5319E7` | Cross-component integration |
| `bug` | `D73A4A` | Defect or incorrect behavior |
| `feature` | `A2EEEF` | New capability or prototype |
| `priority:high` | `B60205` | High priority |
| `priority:medium` | `FBCA04` | Medium priority |
| `priority:low` | `0E8A16` | Low priority |
| `stage:prototype` | `C5DEF5` | Prototype stage |
| `stage:research` | `D4C5F9` | Research stage |
| `stage:integration` | `5319E7` | Integration stage |

## Milestones

Create eight milestones with no due dates. Descriptions and acceptance criteria:

1. **M1 – Research and Dataset Understanding:** inventory actual CICIDS and Zeek sources, labels, fields, provenance, and key network concepts. Accept when both dataset inventories and initial tool/network research are documented.
2. **M2 – Feature Definition and Harmonization:** compare definitions, units, labels, missingness, and live extractability. Accept when a reviewed candidate schema and mapping uncertainties are recorded.
3. **M3 – Independent AI Prototypes:** produce reproducible independent CICIDS and Zeek baselines and evaluations. Accept when each has documented preprocessing, split method, metrics, and limitations.
4. **M4 – Network Lab and Traffic Monitoring:** design and validate isolation and initial monitoring setup. Accept when lab boundaries, authorized test plan, and tool selection rationale are documented.
5. **M5 – Live Feature Extraction:** test extracting agreed candidate features from controlled traffic. Accept when field semantics and parity gaps are documented against the shared schema.
6. **M6 – Prototype Integration:** test the agreed input/output boundary between captured features and independent prototype interfaces. Accept when integration evidence, failures, and open choices are recorded.
7. **M7 – System Architecture and Advanced Development:** document architecture choices based on prior results, including any investigation or authorized response design. Accept when decisions and risk boundaries are reviewed.
8. **M8 – Final Testing, Documentation, and Deployment:** complete end-to-end controlled validation and final project documentation. Accept when reproducible results, limitations, safety, and deployment documentation are reviewed.

## Initial issue backlog

The complete issue titles, descriptions, criteria, labels, and dependencies are in [initial-issues.md](initial-issues.md). This is a ready-to-create local backlog, not a claim that GitHub issues have been created. Keep assignees empty until verified usernames are provided. Dependencies should be linked using `blocked by`/`blocks` relationships or issue references where supported.

## Manual creation sequence

1. An authorized owner creates/chooses `NIDPS-Team`, creates the private `NIDPS` repository, and adds verified members.
2. Create the AI and Network teams, grant Write access, and give the project leader owner/admin rights as appropriate.
3. Apply the label catalog, then create the eight milestones without due dates.
4. Create Issues from the backlog document, attach labels and milestone, and establish dependency links. Avoid assigning members until usernames are supplied.
5. Create the `NIDPS Development` Project, add the repository, configure Status and the saved views above, and add backlog Issues.
6. Configure branch protection/rulesets for `main`: require PRs, at least one approval, passing available checks, and disallow ordinary direct pushes where the plan and owner permissions permit. Recheck bypass permissions.

GitHub features and permission availability vary by organization plan and settings. Never invite invented identities or expose tokens.
