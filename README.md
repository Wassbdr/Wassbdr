<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Wassbdr/Wassbdr/master/trace-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Wassbdr/Wassbdr/master/trace-light.svg">
  <img alt="Career timeline of Wassim Badraoui rendered as a distributed trace: EPITA Engineering Degree (AI & ML) 2021-2026, McKay Brothers 6 months, Ministère des Armées 11 months, Devoteam 6 months (2026), Hospices Civils de Lyon (since Jul 2026)." src="https://raw.githubusercontent.com/Wassbdr/Wassbdr/master/trace-light.svg">
</picture>

AI & ML Engineer (EPITA Engineering Degree in AI & ML, Paris). I build ML and LLM systems designed to hold up in production, from offline clinical NLP and Kubernetes reliability pipelines to bare-metal C99 inference. Currently building local clinical AI tools for **Hospices Civils de Lyon**.

Every repository below ships reproducible benchmarks and explicit failure boundaries next to its headline numbers.

## Featured systems

| Repository | What it does |
|---|---|
| [medanonymize](https://github.com/Wassbdr/medanonymize) | Offline extraction and pseudonymisation of French clinical PDFs and scans (Tesseract layout + deterministic rules + local synthetic CamemBERT tagger + review UI; **98.5%** held-out recall in **63.6 ms** on independent AP-HP `eds-pseudo` templates, zero network calls). |
| [slacheck](https://github.com/Wassbdr/slacheck) | Exact BDD availability verifier and minimum-cost repair solver for microservice call graphs, with OTLP/Jaeger/Tempo import, Sloth/Pyrra/OpenSLO export and SARIF GitHub Action (**108/108** infeasible targets caught on public graphs, presented in the ISSRE 2026 industry session). |
| [sklearn2c](https://github.com/Wassbdr/sklearn2c) | Dependency-free C99 transpiler for 21 scikit-learn estimators and pipelines (`float`, `int16`, `int8`, `--selftest`), verified on Cortex-M0+/M4F/M7 in QEMU (**0 / 283,523** parity mismatches vs `predict()`). |
| [matrix_simple](https://github.com/Wassbdr/matrix_simple) | Select-Then-Analyze GNN root-cause ranking with its full Kubernetes MLOps stack (FastAPI, Prometheus, MLflow `@champion`/`@challenger` gate, ADWIN/Evidently drift suppression, Helm, SHA-256 manifest; validated in shadow mode on a 9-node RKE2 cluster at Devoteam). |
| [murmell](https://github.com/Wassbdr/murmell) | Invisible provenance watermark localisation after splicing, inpainting or cropping (TrustMark, WAM, PixelSeal; **1st overall of 44 teams** at the European AI Championship organised by CISPA and Fraunhofer AISEC with Meta). |
| [condorium](https://github.com/Wassbdr/condorium) | LangGraph multi-agent committee for pairwise proposal comparison (`panel compare`) and two-round idea review with code-enforced anti-sycophancy rules (**79%** held-out accuracy vs **63%** ChatEval, **0%** position-swap flip). |

## Competitions, research & systems

| Repository | What it does |
|---|---|
| [deezcovery](https://github.com/Wassbdr/deezcovery) | Two-stage playlist continuation funnel over 8.3M tracks (`1,000` candidates -> LightGBM `lambdarank` -> 54 listwise transformers): **1st on the public leaderboard at close (0.213), 2nd overall** at the Deezer x Unaite hackathon. |
| [ewat](https://github.com/Wassbdr/ewat) | Pre-outage early warning and anomaly typing for Kubernetes microservices (MMD-RFF + STGCN + look-through drift absorption: **1.4%** false-alarm rate on harmless drift across RCAEval RE1/RE2). |
| [memento](https://github.com/Wassbdr/memento) | Voice-first cognitive memory companion for Alzheimer patients combining Neo4j graph recall, ChromaDB semantic retrieval, Whisper VAD and local TTS. |
| [prog_diff](https://github.com/Wassbdr/prog_diff) | Reverse-mode autodiff engine written from scratch in NumPy up to `Conv2d`, `BatchNorm` and `Adam`. |

## Open-source contributions

Merged fixes in upstream AI & observability infrastructure:
- **[open-telemetry/opentelemetry-rust](https://github.com/open-telemetry/opentelemetry-rust/pull/3558)** (PR #3558): fixed a flush/shutdown race condition in `BatchSpanProcessor`.
- **[BerriAI/litellm](https://github.com/BerriAI/litellm/pull/31060)** (PR #31060): upstream reliability fix in LiteLLM.

## Contact

Open to full-time AI / ML Engineering roles in Paris.

[LinkedIn](https://www.linkedin.com/in/wassim-badraoui) · [wassim.badraoui07@gmail.com](mailto:wassim.badraoui07@gmail.com)
