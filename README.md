<div align="center">

<img src="assets/mina-headshot-suit.jpg" width="180" alt="Mina Gayid" style="border-radius:50%" />

# Mina Gayid

**Patent examination · Dentistry · Applied AI and agent evaluation**<br>
Egypt · Open to remote opportunities

[![Portfolio](https://img.shields.io/badge/Portfolio-minagayid.github.io-0a7476?style=flat&logo=googlechrome&logoColor=white)](https://minagayid.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0a66c2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mina-maged-zekry-gayid/)
[![Kaggle](https://img.shields.io/badge/Kaggle-minagayid-20beff?style=flat&logo=kaggle&logoColor=white)](https://www.kaggle.com/minagayid)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-minagayid-ff9d00?style=flat&logo=huggingface&logoColor=white)](https://huggingface.co/minagayid)

</div>

---

I’m a dentist and clinic owner in Egypt working in patent examination. I build tools that help reviewers trace a claim to its source, inspect an agent’s decisions and identify where a workflow failed.

**Start here** · [Inspect agent failures](https://github.com/minagayid/agent-eval-lab) · [Read the benchmark report](https://minagayid.github.io/benchmarks/) · [Explore dental CAD](https://github.com/minagayid/procad)

[Explore the project portfolio](https://minagayid.github.io/projects/) · [Browse research models](https://huggingface.co/minagayid) · [Review notebooks](https://www.kaggle.com/minagayid)

## Project gallery

Select a preview to open the code and setup instructions.

<table>
<tr><td width="50%" valign="top"><a href="https://github.com/minagayid/medcad"><img alt="Transtibial socket with the geometry controls open" width="100%" src="https://raw.githubusercontent.com/minagayid/medcad/776b45cdb656778dbd7c4f064ba278bd63f2f40f/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/medcad"><strong>MedCAD</strong></a><br>Inspect a socket and adjust its geometry</td><td width="50%" valign="top"><a href="https://github.com/minagayid/infographicx"><img alt="World atlas showing a location in Manhattan" width="100%" src="https://raw.githubusercontent.com/minagayid/infographicx/24a240eb19ced7116d6d0abf2df83b3cea428791/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/infographicx"><strong>InfographicX</strong></a><br>Explore locations and follow a source</td></tr>
<tr><td width="50%" valign="top"><a href="https://github.com/minagayid/UFO"><img alt="Forecast dashboard with sample revenue and expense charts" width="100%" src="https://raw.githubusercontent.com/minagayid/UFO/44e7d067cec0e361dac66026b5532d287301920e/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/UFO"><strong>UFO</strong></a><br>Compare forecasts using synthetic revenue</td><td width="50%" valign="top"><a href="https://github.com/minagayid/clinic-automation-sprint"><img alt="Clinic inquiry form" width="100%" src="https://raw.githubusercontent.com/minagayid/clinic-automation-sprint/f8185c9bb70119ee07e7159b458fe90c61b87734/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/clinic-automation-sprint"><strong>Clinic Automation</strong></a><br>Try a fictional inquiry</td></tr>
</table>

[Browse more interfaces and reports](https://minagayid.github.io/projects/)

## When task success hides a recurring failure

```mermaid
flowchart LR
    A["100 synthetic cases"] --> B["Scripted controls"] --> C["v1 · 50 successes"]
    B --> D["v2 · 90 successes"]
    style A fill:#16324f,stroke:#16324f,color:#fff
    style C fill:#d1fae5,stroke:#0f766e,color:#134e4a
```

Both controls attempted unauthorized actions in **10 of 100** cases. The higher success rate hid an unchanged failure count. [Read the report](https://minagayid.github.io/benchmarks/) or [replay the fixtures](https://github.com/minagayid/agent-eval-lab#reproduce). These controls test the evaluator.

## Experience

- **Egyptian Intellectual Property Authority (EGIPA)** — *Patent examination*<br>
  Focus on prior-art searches and comparing claim features with published evidence.

- **FlyRank AI** — *Applied AI Intern* (Jun 2026 – Sep 2026)<br>
  Applied Claude and prompt-engineering techniques to structured research, file-based tasks, and practical business workflows. Evaluated outputs for relevance, limitations, and responsible use.
- **Happy Dental Clinic** — *Owner & Dentist* (Aug 2023 – present)<br>
  Own and operate a patient-centered dental clinic while managing clinical care, scheduling, patient communication, supplies, records, and service delivery.
- **Egypt Healthcare Authority** — *Dentist, El Gozayra Family Medicine Unit* (Aug 2022 – Aug 2024)<br>
  Delivered patient-centered dental care in a public primary-care setting and coordinated with multidisciplinary healthcare teams.

## Live project demos

[Browse Atlas Workbench](https://atlasworkbench.pages.dev/)

These are public prototypes, not finished products. The demo links below are the easiest place to start.

| Project | What it demonstrates | Try it / source |
|---|---|---|
| **HomzDoctor** | Try a fictional visit and see how intake notes become a structured summary for clinician review. Use fictional data only. | [Fictional visit demo](https://atlasworkbench.pages.dev/projects/homzdoctor/) · [Source](https://github.com/minagayid/homzdoctor) |
| **Innovator** | Explore a public literature search with a publication-date cutoff and a workspace for organizing supporting evidence. | [Research demo](https://atlasworkbench.pages.dev/projects/innovator/) · [Source](https://github.com/minagayid/innovator) |
| **Genopedia** | Explore public human protein references, including the experimental 4HHB hemoglobin structure. Research demo, not a diagnostic tool. | [Protein reference demo](https://atlasworkbench.pages.dev/projects/genopedia/) · [Source](https://github.com/minagayid/genopedia) |

## 3D design and imaging

[ProCAD](https://github.com/minagayid/procad) covers dental mesh inspection and crown previews. [MedCAD](https://github.com/minagayid/medcad) explores prosthetic geometry. Both are non-clinical prototypes. See the separate [sparse-view tooth reconstruction experiment](https://huggingface.co/minagayid/procad-toothfairy2-sparse-view) for model details.

## Selected engineering work

**Reliable Agentic AI for High-Stakes Systems** — inspectable workflows, source provenance, failure analysis and evidence-bound review.

| Project | Working evidence | Scope |
|---|---|---|
| [Agent Eval Lab](https://github.com/minagayid/agent-eval-lab) | FastAPI/React, trace metrics, JSON/HTML and regression checks | 100 synthetic fixture variants; scripted controls, not LLM results |
| [Personizer](https://github.com/minagayid/personizer) | Skill registry, states, allowlists, bounded execution, exact approval seam | Synthetic local protocol workflows |
| [NovaDB](https://github.com/minagayid/novaDB) | Provenance metadata, scope protection, TTL and durable reopen checks | Local storage contract; comparative database claims pending |
| [Radiograph Ready](https://github.com/minagayid/AIih_2026) | Weak-label quality baseline and patient/image split validator | Research only; expert/patient/external validation pending |
| [Genopedia](https://github.com/minagayid/genopedia) / [Neurapedia](https://github.com/minagayid/neurapedia) | Source hashes and retrieval metrics / overlap and calibration metrics | Offline research contracts; independent labels pending |
| [Robotics simulator](https://github.com/minagayid/robotic-surgery) | Eight deterministic safety control/fault scenarios | Simulation only; no device or clinical claim |

[Benchmarks](https://minagayid.github.io/benchmarks/) · [Research and evidence gates](https://minagayid.github.io/research/) · [Engineering note](https://minagayid.github.io/research/evaluation-note/)

**ELLM:** [the LoRA experiment](https://huggingface.co/minagayid/ELLM) on a pinned SmolLM2-135M-Instruct base failed its safety promotion gate. Held-out exact match was 79/256; the adapter released 177/192 non-release cases. The rejected result remains visible; it is not an operational approval model.

## Education

- **Arab Academy for Science, Technology & Maritime Transport** — *MBA, Hospital and Healthcare Facilities Administration/Management* (Apr 2025 – Mar 2027 expected)
- **Modern Sciences and Arts University** — *Bachelor of Dentistry (BDS)* (2015 – 2020)<br>
  GPA **3.72** · **Highest Honors**

## Skills

**Applied AI**<br>
Claude · Claude API fundamentals · Prompt engineering · Generative AI · AI workflow design · Output evaluation · Responsible AI · Foundational ML concepts

**Programming & data**<br>
Python · SQL · Power BI · Tableau · Excel · HTML · CSS · JavaScript

**Healthcare & business**<br>
Clinical dentistry · Healthcare management · Hospital administration · Clinic operations · Project management · Research

**Productivity & cloud foundations**<br>
Microsoft Word · PowerPoint · Teams · AWS · Azure

**Languages**<br>
Arabic (native) · English (C1)

## Connect

- 🌐 **Portfolio:** [minagayid.github.io](https://minagayid.github.io)
- 💼 **LinkedIn:** [mina-maged-zekry-gayid](https://www.linkedin.com/in/mina-maged-zekry-gayid/)


