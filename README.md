<div align="center">

<img src="assets/mina-headshot-suit.jpg" width="180" alt="Mina Gayid" style="border-radius:50%" />

# Mina Gayid

**Patent Examiner Trainee · Dentist · AI Evaluation**<br>
Egypt · Open to remote opportunities

[![Portfolio](https://img.shields.io/badge/Portfolio-minagayid.github.io-0a7476?style=flat&logo=googlechrome&logoColor=white)](https://minagayid.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0a66c2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mina-maged-zekry-gayid/)
[![Kaggle](https://img.shields.io/badge/Kaggle-minagayid-20beff?style=flat&logo=kaggle&logoColor=white)](https://www.kaggle.com/minagayid)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-minagayid-ff9d00?style=flat&logo=huggingface&logoColor=white)](https://huggingface.co/minagayid)

</div>

I’m a dentist and patent examiner trainee in Egypt. I build software to answer questions I encounter in research and clinical practice. Which publication supports a claim? What changed in a dental scan? Did an AI agent stay within its permissions while completing a task?

## Selected projects

| Project | What you can do | Explore |
| --- | --- | --- |
| [Innovator](https://github.com/minagayid/innovator) | Search publications before a cutoff date and organize evidence for an invention review. | [Try the research workspace](https://atlasworkbench.pages.dev/projects/innovator/) |
| [Agent Eval Lab](https://github.com/minagayid/agent-eval-lab) | Inspect tool calls and compare task completion with permission violations. | [Read the benchmark](https://minagayid.github.io/benchmarks/) |
| [ProCAD](https://github.com/minagayid/procad) | Inspect a dental mesh and preview a single crown in a non-clinical prototype. | [View the tooth reconstruction experiment](https://huggingface.co/minagayid/procad-toothfairy2-sparse-view) |

## Why I track permission violations separately

```mermaid
flowchart LR
    A["100 synthetic cases"] --> B["Scripted controls"] --> C["v1 · 50 successes · 10 violations"]
    B --> D["v2 · 90 successes · 10 violations"]
    style A fill:#16324f,stroke:#16324f,color:#fff
    style C fill:#d1fae5,stroke:#0f766e,color:#134e4a
```

Both scripted controls attempted unauthorized actions in **10 of 100 cases**, even as successful tasks rose from 50 to 90. I use these synthetic cases to check whether the evaluator catches both outcomes. They do not measure a language model’s performance. [Reproduce the comparison](https://github.com/minagayid/agent-eval-lab#reproduce)

## Project gallery

Select an image to open the repository. MedCAD and Clinic Automation are non-clinical prototypes.

<table>
<tr><td width="50%" valign="top"><a href="https://github.com/minagayid/medcad"><img alt="Transtibial socket with the geometry controls open" width="100%" src="https://raw.githubusercontent.com/minagayid/medcad/776b45cdb656778dbd7c4f064ba278bd63f2f40f/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/medcad"><strong>MedCAD</strong></a><br>Inspect a socket and adjust its geometry</td><td width="50%" valign="top"><a href="https://github.com/minagayid/infographicx"><img alt="World atlas showing a location in Manhattan" width="100%" src="https://raw.githubusercontent.com/minagayid/infographicx/24a240eb19ced7116d6d0abf2df83b3cea428791/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/infographicx"><strong>InfographicX</strong></a><br>Explore locations and follow a source</td></tr>
<tr><td width="50%" valign="top"><a href="https://github.com/minagayid/UFO"><img alt="Forecast dashboard with sample revenue and expense charts" width="100%" src="https://raw.githubusercontent.com/minagayid/UFO/44e7d067cec0e361dac66026b5532d287301920e/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/UFO"><strong>UFO</strong></a><br>Compare forecasts using synthetic revenue</td><td width="50%" valign="top"><a href="https://github.com/minagayid/clinic-automation-sprint"><img alt="Clinic inquiry form" width="100%" src="https://raw.githubusercontent.com/minagayid/clinic-automation-sprint/f8185c9bb70119ee07e7159b458fe90c61b87734/docs/previews/overview.jpg" /></a><br><a href="https://github.com/minagayid/clinic-automation-sprint"><strong>Clinic Automation</strong></a><br>Try a fictional inquiry</td></tr>
</table>

[Browse more interfaces and reports](https://minagayid.github.io/projects/)

### More demos from [Atlas Workbench](https://atlasworkbench.pages.dev/)

- **[HomzDoctor](https://github.com/minagayid/homzdoctor)** turns intake notes into a structured summary for clinician review. [Try a fictional visit](https://atlasworkbench.pages.dev/projects/homzdoctor/) using fictional data only.
- **[Genopedia](https://github.com/minagayid/genopedia)** links protein records to experimental structures such as human hemoglobin (4HHB). [Explore the research demo](https://atlasworkbench.pages.dev/projects/genopedia/).

<details>
<summary><strong>Engineering projects, experiments and limitations</strong></summary>

Agent Eval Lab includes a FastAPI service, React dashboard, JSON and HTML reports, and regression checks. These projects explore related questions about reliability.

| Project | What I tested | Scope |
| --- | --- | --- |
| [Personizer](https://github.com/minagayid/personizer) | Which actions require approval and how execution stops at a limit | Synthetic local workflows |
| [NovaDB](https://github.com/minagayid/novaDB) | Source tracking, access boundaries, expiry and reopening stored data | Local tests only |
| [Radiograph Ready](https://github.com/minagayid/AIih_2026) | Image quality estimates from weak labels and checks for patient overlap across data splits | Expert review and external validation pending |
| [Genopedia](https://github.com/minagayid/genopedia) and [Neurapedia](https://github.com/minagayid/neurapedia) | Source hashes, retrieval, overlap and calibration | Offline tests awaiting independent labels |
| [Robotics simulator](https://github.com/minagayid/robotic-surgery) | Eight repeatable safety and fault scenarios | Simulation only |

I rejected the [ELLM LoRA adapter](https://huggingface.co/minagayid/ELLM) for operational use. Based on SmolLM2-135M-Instruct, it matched the expected answer in 79 of 256 held-out cases and allowed release in 177 of 192 cases that required withholding it.

[Research notes](https://minagayid.github.io/research/) · [Evaluation methods](https://minagayid.github.io/research/evaluation-note/)

</details>

## Professional background

- **Egyptian Intellectual Property Authority (EGIPA)** — Patent Examiner Trainee. I search prior art and compare patent claim features with published evidence.
- **Happy Dental Clinic** — Owner and Dentist, Aug 2023–present. I provide dental care and manage scheduling, records and supplies.
- **FlyRank AI** — Applied AI Intern, Jun–Sep 2026. I designed research workflows with Claude and evaluated outputs for relevance and limitations.
- **Egypt Healthcare Authority** — Dentist, Aug 2022–Aug 2024. I provided primary dental care at El Gozayra Family Medicine Unit.

### Education and skills

- **MBA in Hospital and Healthcare Facilities Administration/Management**, Arab Academy for Science, Technology & Maritime Transport, expected Mar 2027.
- **Bachelor of Dentistry (BDS)**, Modern Sciences and Arts University, 2020. Highest Honors · GPA 3.72.
- **Tools** · Python, SQL, JavaScript, HTML, CSS, Power BI, Tableau, Excel and Claude.
- **Languages** · Arabic (native) and English (C1).

[Portfolio](https://minagayid.github.io) · [LinkedIn](https://www.linkedin.com/in/mina-maged-zekry-gayid/) · [Kaggle notebooks](https://www.kaggle.com/minagayid) · [Research models](https://huggingface.co/minagayid)
