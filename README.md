# Predictive maintenance analysis - AI4I 2020 Dataset
A first exploration into failure patterns using the AI4I 2020 Predictive Maintenance datset, analyzed with plain Python (no pandas)
## Dataset
10,000 rows of simulated industrial machine data including sensor readings (torque, rotational speed, tool wear, temperature) and whether there was a machine failure.Dataset available on [Kaggle](https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020) as the "AI4I 2020 Predictive Maintenance Dataset".
## Questions Explored
1. **Overall failure rate** — What fraction of machines failed?
2. **Tool wear vs failure** — Do machines that fail show higher tool wear?
3. **Torque vs failure** — Does torque range differ between failed and 
   non-failed machines?
4. **Failure rate by product quality type (L/M/H)** — Does component 
   quality affect failure likelihood?

## Findings
- **Failure rate:** 3.39% of machines failed (339 out of 10,000).
- **Tool wear:** Failed machines had a notably higher average tool wear 
  (143.8 min) compared to non-failed machines (106.7 min), consistent 
  with the expectation that tool degradation increases mechanical stress 
  over time.
- **Torque:** Failures occurred across the full torque range (3.8–76.6 Nm), 
  matching the overall dataset range — meaning torque alone isn't a 
  strong standalone predictor of failure.
- **Quality type:** Failure rate was highest for Type L (3.92%), followed 
  by Type M (2.77%) and Type H (2.09%) — even after adjusting for the 
  different sample sizes of each type. This aligns with the intuition 
  that lower-grade components fail more readily under equivalent 
  operating stress.

## Tools Used
Plain Python (loops, conditionals) — deliberately avoiding pandas at this 
stage to build a solid grasp of the underlying logic before using 
higher-level libraries.

## Author
Shravani Pattar — Mechanical Engineering student, NIT Trichy