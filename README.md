# NIDPS — AI-Powered Network Intrusion Detection and Prevention System

NIDPS is a university graduation project exploring a complete network security workflow: capture traffic, derive flow features, detect suspicious activity, investigate risk, and evaluate authorized response actions. The project is in research and prototype planning; its final architecture and model integration strategy are undecided.

## Problem and objectives

Network environments produce large volumes of traffic that are difficult to inspect manually. The team will study machine learning and network monitoring methods that could help identify malicious behavior while preserving clear validation, investigation, and safety controls.

- Start with CICIDS2017 and an available Zeek-based dataset; inspect each source before defining mappings.
- Build and compare independent dataset prototypes before considering integration.
- Harmonize feature meaning, types, units, and labels carefully.
- Research live feature extraction and an isolated virtual lab.
- Explore traffic and detection visualization, then evaluate an end-to-end prototype.
- Keep automated response research limited to explicitly authorized lab environments.

## Status

**Setup and research stage.** No detection models, capture system, or ensemble are implemented. Dataset formats and technology choices remain under evaluation.

## Teams

- **AI Team:** CICIDS2017 and Zeek subteams develop independent, documented prototypes; shared AI work defines candidate schema and evaluation conventions.
- **Network Team:** researches monitoring and feature extraction, lab isolation, networking fundamentals, traffic experiments, and visualization.
- **Project leader:** coordinates decisions, issues, reviews, milestones, and integration planning.

Membership and usernames have not yet been added.

## Technologies under evaluation

Python is the expected prototyping language. Zeek, Wireshark, tcpdump, CICFlowMeter, Scapy, Linux VMs, VirtualBox, and Docker are candidates for investigation, not mandated components. Machine-learning libraries and visualization frameworks will be selected after the first research tasks.

## Repository map

See [docs/README.md](docs/README.md) for documentation conventions and the full map. Raw datasets, processed datasets, trained weights, captures, and environment secrets stay outside Git.

## Datasets

CICIDS2017 is the initial baseline target. The Zeek dataset is not yet specified. Record source, license, acquisition date, format, labels, and transformations in dataset documentation before use. Never commit restricted or large data files.

## Getting started

1. Install Python 3.10 or newer and Git.
2. Clone the repository and create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Read [CONTRIBUTING.md](CONTRIBUTING.md), then select a GitHub Issue and create a feature branch.
4. Download datasets only from their approved sources and keep them in ignored `data/raw/` paths.

The root requirements file intentionally contains no ML stack while libraries are undecided.

## Workflow

Use a short-lived branch and Pull Request for every change. Link the relevant Issue, describe validation, request at least one review where repository permissions allow, and merge only after checks pass. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Safety

Traffic capture and simulated attacks must be authorized and confined to an isolated lab. Do not scan or disrupt third-party systems. See [SECURITY.md](SECURITY.md).

## Roadmap

1. Understand each dataset and networking concepts.
2. Define and validate the initial feature dictionary and label mapping.
3. Build separate CICIDS and Zeek prototypes.
4. Establish the isolated lab and investigate live extraction.
5. Compare prototype interfaces and test captured traffic.
6. Decide future integration and response architecture based on evidence.
7. Complete final testing, documentation, and deployment planning.

See [docs/project-management/github-setup.md](docs/project-management/github-setup.md) for the planned GitHub organization, labels, milestones, issues, and Project board setup.
