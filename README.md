<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.gif" />
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.gif" />
    <img src="assets/hero-dark.gif" width="100%" alt="Wassim Badraoui: 3D ASCII cutaway manifold, live EWAT MMD2 oscilloscope, and animated technical specimens for sklearn2c, slacheck, medanonymize, murmell, deezcovery, and condorium" />
  </picture>
</div>

<br />

**AI & ML Engineer** (EPITA 2026) building production ML systems from offline clinical NLP and formal SLA verification to C99 embedded compilers and AVX2/CUDA kernels. Currently AI Engineer at **Hospices Civils de Lyon**; previously Devoteam Research (Kubernetes AIOps), Ministère des Armées (multimodal RAG), and McKay Brothers (low-latency Rust). Open to a full-time AI / ML engineering role in Paris, available immediately.

---

### Plate 01 // Flagship Systems (click any plate to open the repository)

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/medanonymize">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-01-medanonymize-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-01-medanonymize-light.svg" />
          <img src="assets/card-01-medanonymize-dark.svg" width="100%" alt="medanonymize: 98.5% recall on AP-HP eds-pseudo held-out, 63.6 ms CPU, 100% offline clinical NLP" />
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/slacheck">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-02-slacheck-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-02-slacheck-light.svg" />
          <img src="assets/card-02-slacheck-dark.svg" width="100%" alt="slacheck: 108/108 infeasible public graphs caught, 0 FP, ISSRE 2026 industry session" />
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/sklearn2c">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-03-sklearn2c-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-03-sklearn2c-light.svg" />
          <img src="assets/card-03-sklearn2c-dark.svg" width="100%" alt="sklearn2c: 0/283,523 mismatches vs predict(), 3.3 KB Flash, 32 B RAM, bit-exact IEEE-754 int32 compares" />
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/matrix_simple">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-04-matrix_simple-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-04-matrix_simple-light.svg" />
          <img src="assets/card-04-matrix_simple-dark.svg" width="100%" alt="matrix_simple: 3.47 ms on 512x512 GEMM, 77.4 GFLOP/s, 125x over naive C, AVX2 FMA + cache blocking" />
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/murmell">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-05-murmell-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-05-murmell-light.svg" />
          <img src="assets/card-05-murmell-dark.svg" width="100%" alt="murmell: 1st/44 European AI Championship 2026 Task 1, 0.8328 hidden test, 16 GPUs" />
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Wassbdr/condorium">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-06-condorium-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="assets/card-06-condorium-light.svg" />
          <img src="assets/card-06-condorium-dark.svg" width="100%" alt="condorium: 79% vs 63% ChatEval, 0% position flip, 2,703 tokens/decision" />
        </picture>
      </a>
    </td>
  </tr>
</table>

> *"Wassim does not settle for applying tools or libraries; he takes the time to dissect underlying mechanisms."*
>
> *Jeremy Mechouche, Supervisor, Devoteam Research & Innovation*

---

### Plate 02 // Distributed Career Trace

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="trace-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="trace-light.svg" />
    <img src="trace-light.svg" width="100%" alt="Career timeline rendered as an OpenTelemetry trace: EPITA 2021-2026, McKay Brothers 6 months, Ministere des Armees 11 months, Devoteam Research 6 months, Hospices Civils de Lyon since July 2026" />
  </picture>
</div>

---

### Plate 03 // Field Log & Upstream Contributions

```text
+---------------------------------------------------------------------------------------------------+
| SPECIMEN LOG // ADDITIONAL REPOSITORIES, COMPETITIONS & MERGED UPSTREAM WORK                      |
+--------------------+------------------------------------------------------------------------------+
| deezcovery         | Deezer x Unaite 2026 · 1st on the public leaderboard at close (0.213)        |
|                    | 8.3M -> 1,000 -> 256 -> 50 funnel · 54 listwise transformers                 |
|                    | Refused a +0.003 test-order leak on principle                                |
+--------------------+------------------------------------------------------------------------------+
| ewat               | Kubernetes AIOps (Devoteam Research) · 1.4% false alarms, 0.80 Avg@1         |
|                    | Online MMD2 drift gate + STA ranker on 9-node RKE2 with 400+ workloads       |
+--------------------+------------------------------------------------------------------------------+
| memento            | Offline voice-to-knowledge desktop app (Tauri / Rust / Whisper / Ollama)     |
|                    | Sub-2 s audio capture -> local transcription -> semantic search              |
+--------------------+------------------------------------------------------------------------------+
| gpu / benchmarks   | C++/CUDA CNN inference (~4x speedup vs PyTorch FP32, shared-mem tiled conv)  |
|                    | PINKCC medical imaging challenge: 7th / 42 teams                             |
|                    | H Company Agentic Hackathon (Nov 2026): 2nd place                            |
+--------------------+------------------------------------------------------------------------------+
| upstream PRs       | open-telemetry/opentelemetry-rust #3558 (merged)                             |
|                    | BerriAI/litellm #31060 (merged)                                              |
+--------------------+------------------------------------------------------------------------------+
```

Quick links: [`deezcovery`](https://github.com/Wassbdr/deezcovery) · [`ewat`](https://github.com/Wassbdr/ewat) · [`memento`](https://github.com/Wassbdr/memento) · [`opentelemetry-rust#3558`](https://github.com/open-telemetry/opentelemetry-rust/pull/3558) · [`litellm#31060`](https://github.com/BerriAI/litellm/pull/31060)

---

<p align="center">
  Paris · Available immediately ·
  <a href="https://linkedin.com/in/wassim-badraoui">LinkedIn</a> ·
  <a href="mailto:wassim.badraoui07@gmail.com">wassim.badraoui07@gmail.com</a>
</p>
