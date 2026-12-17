# Claims Without Trials: A Task-Level Disclosure Label for Home and Care Robots

Code and data for the CS 8001 Physical AI Seminar paper by Navya Janga (Georgia Tech, Fall 2026).

The paper audits the product pages of the ten general-purpose home robots and care robots publicly offered in English and argues that each advertised task should come with its trial data in a standardized label.

## Reproduce the results

Requires Python 3 and the standard library only.

```
python3 analysis/analysis10.py analysis/results10.json   # every proportion, interval and bound in the paper
python3 analysis/agreement.py                             # Cohen's kappa for each AI pass, with every disagreement
```

The kappa intervals use a 5,000-draw bootstrap with seed 0. Everything else is deterministic.

## Contents

| Path | What it is |
|---|---|
| `paper/` | LaTeX source, style file and compiled PDF |
| `analysis/analysis10.py` | Computes the results from the author's codes (codes and funding are listed at the top of the script) |
| `analysis/agreement.py` | Agreement between the author's codes and the two AI passes |
| `analysis/results10.json`, `agreement_output.txt` | Outputs of the two scripts |
| `data/coding_workbook.xlsx` | Codebook and coding rules ("How to code"), every code with the source and quoted evidence ("Coding"), funding, prices and dates with sources ("Facts"), and excluded candidates ("Excluded") |
| `data/codes_author.csv` | The author's 154 codes, which the paper reports |
| `data/codes_ai_opus.csv`, `data/codes_ai_sonnet.csv` | Independent AI passes (Claude Opus 5.5, high effort; Claude Sonnet 5.5, medium effort), used only to check the author's codes |
| `data/search_log.md`, `data/candidates.csv` | Logged candidate and funding search (16 December 2026), run before the scope was narrowed to ten robots |

## Data snapshot

Current pages were read on 17 December 2026. Live pages change, so current-page codes are tied to that date. Launch sources are listed in Appendix A of the paper.

## AI use

The author coded every value the paper reports. Claude (Anthropic) drafted and formatted the paper and wrote the analysis code at the author's direction, and two Claude models coded the values independently to check the author's pass; see Section 8 of the paper.
