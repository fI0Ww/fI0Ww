# Engineering evidence

Selected independent work by Yosef Ali. The demonstrations below show specific working features and actual experiment outputs, rather than client testimonials. Business records in the prototypes and the HopAudit sample are illustrative. The commercial projects' source code remains private.

## Web applications and release quality

### TKSavr

A multilingual media-processing web application. The project covers interface implementation, media processing workflows, automated testing and deployment.

- [Project website](https://tksavr.com)
- Technologies and workflows: frontend and backend integration, Git, automated QA and CI/CD.

### HopAudit Studio

A technical SEO and migration quality-assurance toolkit. The sample report shows a two-step redirect chain, a successful HTTP response alongside a noindex directive, missing page metadata and a canonical mismatch. These are migration checks, not proof of search-engine indexing or ranking.

- [Illustrative report (JSON)](hopaudit-sample.json)
- [Offline report consistency checker (Python)](verify_hopaudit_sample.py)
- Reproduce the evidence check: download both files to the same directory and run `python verify_hopaudit_sample.py`.
- Observed result: **9/9 checks passed**, including a negative control that rejects an incorrect redirect count. This small checker validates the sample output's internal consistency; it is not a live crawl or a test of HopAudit's complete implementation.

## AI workflow prototypes

| Prototype | Demonstrated result | Public walkthrough |
| :--- | :--- | :--- |
| OpsDesk | Reviewed a sample late order, recommended a next step and generated a human-approved simulated ticket. | [Watch the demo](https://www.linkedin.com/feed/update/urn:li:activity:7541597570645561345/) |
| Relay | Turned a sample request into a three-unit quote of $297, with human approval before any action. | [Watch the demo](https://www.linkedin.com/feed/update/urn:li:activity:7541598598564642819/) |
| Signal | Reviewed six fictional opportunities totaling $186,500; calculated an illustrative weighted planning estimate of $99,805. | [Watch the demo](https://www.linkedin.com/feed/update/urn:li:activity:7541599464084496385/) |

No real customer records, external actions, billed transactions or revenue forecasts are represented by these examples.

## Open-source experiments

### Agent Sprite Forge v1.2.0 — animation assembly

Tested the upstream open-source release using an original 13-piece robot sprite and six manually authored poses.

- **16** exported frames, nine unique images.
- **1.6 seconds** of animation.
- Foot pixels remained unchanged throughout the cycle.
- **76%** of occupied positions changed over the cycle; this describes visual motion, not a time-saving or performance benchmark.
- No paid API was used for this test. Image generation was not part of the experiment.

[Published visual results](https://www.linkedin.com/feed/update/urn:li:activity:7543802917128945665/) · [Upstream project](https://github.com/0x0funky/agent-sprite-forge)

---

[Back to profile](../README.md)
