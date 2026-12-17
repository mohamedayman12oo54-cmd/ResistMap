<p align="center">
  <img src="assets/banner.svg" alt="ResistMap: research-only E. coli ceftazidime resistance prediction" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/use-research%20only-c98500" alt="Use: research only">
  <img src="https://img.shields.io/badge/clinical%20use-no-d03b3b" alt="Clinical use: no">
  <img src="https://img.shields.io/badge/organism-E.%20coli-2a78d6" alt="Organism: E. coli">
  <img src="https://img.shields.io/badge/evaluation-study--held--out-0f172a" alt="Evaluation: study-held-out">
  <img src="https://img.shields.io/badge/code-not%20yet%20published-lightgrey" alt="Code: not yet published">
</p>

<p align="center">
  <a href="#results">Results</a> ·
  <a href="#pipeline">Pipeline</a> ·
  <a href="#data-audit">Data audit</a> ·
  <a href="#why-hold-out-whole-studies">Evaluation</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

**ResistMap asks a simple question:** how much of *E. coli* ceftazidime resistance can be predicted, and how much of that survives on a study the model has never seen?

It audits the public BV-BRC / Arcadia data (broken IDs, duplicates, conflicting labels), then trains Dummy and Logistic Regression baselines with study-held-out evaluation. Country and year alone sit near chance (balanced accuracy 0.36); adding AMR gene calls lifts it to about 0.58–0.60. Intermediate stays hard.

> [!CAUTION]
> Research code only. No clinical claims. Do not use it for diagnosis or treatment decisions.

> [!NOTE]
> The Windows demo uses the included synthetic evidence fixtures. The scores below summarize the project's reported study-held-out evaluation.

## Run the demo

Follow the [Windows demo setup](frontend/RESTORED-DASHBOARD.md) to run the research dashboard, PostgreSQL, and the AI Research Lab locally.

## Results

<img src="assets/results.svg" alt="Balanced accuracy on unseen studies" width="100%">

| Features | Balanced accuracy on unseen studies |
| :--- | ---: |
| *Reference: 3-class chance* | *0.33* |
| Country + year | 0.36 |
| + AMR gene calls | ≈ 0.58–0.60 |

- **Country and year** barely clear chance.
- **AMR gene calls** lift the score, but it remains far from reliable.
- **Intermediate** is still the hard class.

## Pipeline

```mermaid
flowchart TD
    A[("Public data<br/>BV-BRC / Arcadia")] --> B["Audit<br/>IDs, duplicates, label conflicts"]
    B --> C["Hold out whole studies"]
    C --> D["Dummy baseline"]
    C --> E["Logistic Regression"]
    D --> F(["Score on unseen studies"])
    E --> F
```

## Data audit

| Check | Why it matters |
| :--- | :--- |
| **Broken IDs** | Records can be linked to the wrong isolate |
| **Duplicates** | One isolate on both sides of a split inflates scores |
| **Conflicting labels** | Different S / I / R calls leave no clear target |

## Why hold out whole studies

| | Random split | Study-held-out split |
| :--- | :--- | :--- |
| Test isolates come from | studies also seen in training | studies absent from training |
| Study-specific lab methods and breakpoints | can be learned and reused | cannot be learned from the test study |
| Question answered | *Does it work on more of the same?* | *Does it travel?* |

## Class imbalance in a candidate source

<img src="assets/candidate-labels.svg" alt="Ceftazidime label counts in a candidate external source" width="100%">

This source is **not behind the results above**. It illustrates how rare Intermediate can be.

- **Source:** [EMBL-EBI AMR portal](https://www.ebi.ac.uk/amr), release 2026-07, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Changes made:** filtered to *E. coli* and ceftazidime, counted by label, and plotted
- **Caveat:** search-result counts read on 28 November 2026. The portal draws heavily on BV-BRC, so overlap must be removed by accession before any use
- **Citation:** Dickens E, Derelle R, Beardmore R, et al. *A comprehensive AMR genotype-phenotype database (CABBAGE).* bioRxiv, 2025. [doi:10.1101/2025.11.12.688105](https://doi.org/10.1101/2025.11.12.688105)

## Repository layout

```text
ResistMap/
├── assets/       # banner and charts
├── .gitignore
└── README.md
```

## Roadmap

- [ ] Publish the data audit code
- [ ] Publish training and study-held-out evaluation scripts
- [ ] Add environment file and reproduction steps
- [ ] Report per-study and per-class scores
- [ ] Check candidate external data for overlap by accession
- [ ] Choose a license
