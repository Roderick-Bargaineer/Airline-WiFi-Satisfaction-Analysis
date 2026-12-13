# Inflight Wi-Fi & Customer Experience Analysis

**Author:** Roderick Bargaineer  
**Tools:** Python | SQL | DuckDB | Tableau | Scikit-learn | Streamlit  
**Focus:** Customer Product Analytics, Passenger Satisfaction & Predictive Modeling

## Project Overview

This independent portfolio project evaluates the relationship between inflight Wi-Fi service quality and overall passenger satisfaction. The analysis identifies customer segments with product improvement opportunities and measures the incremental predictive value of inflight connectivity ratings.

[**Launch the interactive dashboard ↗**](https://airline-wifi-satisfaction-analysis-ph8infkpdxibyxogygv2ls.streamlit.app/)

Explore customer segments and compare baseline and scenario satisfaction estimates in the hosted Streamlit app. This is an independent, non-causal survey scenario analysis, not an official airline forecast.

## Executive summary

| Survey coverage | Predictive value of Wi-Fi | Customer opportunity |
|---|---|---|
| 100,801 applicable training responses | Test accuracy improved from 91.08% to 93.04% | Business travel / Business class and personal travel / Economy contributed 72.76% of low ratings |

The findings support investigating inflight connectivity as a product improvement opportunity. They do not quantify the causal impact of improving connectivity.

## Interactive scenario simulator

A Streamlit application is included to explore how changing Wi-Fi ratings changes model-estimated satisfaction across the same held-out passenger profiles.

- Filter by cabin class, travel purpose and customer type.
- Choose a target Wi-Fi rating and whether to update only low ratings (1–2) or all ratings below the target.
- Compare baseline and scenario mean predicted satisfaction, percentage-point difference, and number of affected profiles.
- Review observed sample sizes, held-out model performance and probability-error metrics.

The app retrains the notebook's regularized logistic regression models using the provided training CSV, then evaluates the models on the separate test CSV. The scenario changes only the Wi-Fi rating, holding other recorded survey features fixed. These are conditional model estimates, not a forecast of the impact of an actual Wi-Fi upgrade.

**Run locally (from the repository root):**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Application files: [Streamlit app](app.py) · [Model and scenario logic](wifi_model.py) · [Dependencies](requirements.txt).

The application was successfully launched locally on the full dataset. A hosted Streamlit link is provided above; independent verification of public access and the hosted charts is outstanding. Dependency ranges are documented but an exact environment lock is outstanding.

## Business Objectives

- Evaluate the relationship between Wi-Fi ratings and passenger satisfaction.
- Identify differences between business and leisure travelers.
- Prioritize customer segments for potential connectivity improvements.
- Measure the predictive contribution of Wi-Fi ratings using logistic regression.
- Communicate actionable insights through an executive dashboard.

## Executive dashboard

The Tableau dashboard summarizes survey KPIs, satisfaction trends, customer segments and model performance. Download the [packaged Tableau workbook](Inflight%20Wi-Fi%20%26%20Customer%20Experience%20Analysis.twbx) or view the [Tableau workbook source](Inflight%20Wi-Fi%20%26%20Customer%20Experience%20Analysis.twb). Both files are included; successful reopening in Tableau has not been independently verified. A dashboard screenshot is still to be added. Supporting [analytical outputs](Airline-Wifi-Satisfaction-Analysis/outputs) are also included.

## Project files

- [Jupyter analysis notebook](Airline-Wifi-Satisfaction-Analysis/notebooks/Wifi_Satisfaction_Analysis.ipynb) — Python exploration, DuckDB SQL, statistical tests, logistic regression and export code, with saved results.
- [Customer segment opportunities](Airline-Wifi-Satisfaction-Analysis/outputs/customer_opportunities.csv)
- [Wi-Fi rating thresholds](Airline-Wifi-Satisfaction-Analysis/outputs/wifi_rating_thresholds.csv)
- [Model performance](Airline-Wifi-Satisfaction-Analysis/outputs/model_performance.csv)
- [Adjusted odds ratios](Airline-Wifi-Satisfaction-Analysis/outputs/wifi_odds_ratios.csv)

## Reproduce the analysis

1. Clone this repository and install dependencies from the root: `python -m pip install -r requirements.txt`.
2. Enter `Airline-Wifi-Satisfaction-Analysis/notebooks` and launch `python -m notebook`.
3. Open `Wifi_Satisfaction_Analysis.ipynb` and run the cells in order. The notebook reads `../Data/train.csv` and `../Data/test.csv` relative to its notebook directory and writes analytical outputs to `../outputs`.

The saved notebook records Python 3.14.5; exact results may vary with library versions. Full rerun verification is outstanding.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Analyzed training survey responses | 100,801 |
| Average Wi-Fi rating | 2.81 / 5 |
| Low Wi-Fi rating rate | 43.32% |
| Overall passenger satisfaction | 41.60% |
| Chi-square statistic | 24,816.15 |
| Cramér's V | 0.4962 |

Low Wi-Fi ratings are defined as ratings of 1 or 2. Responses with Wi-Fi ratings of zero were excluded from the primary analysis.

## Key Findings

### 1. Wi-Fi Satisfaction Threshold

Overall passenger satisfaction differs substantially across Wi-Fi service ratings.

| Wi-Fi Rating | Overall Satisfaction |
|---|---:|
| 1 | 32.54% |
| 2 | 24.87% |
| 3 | 25.06% |
| 4 | 59.90% |
| 5 | 99.08% |

The difference between ratings of 3 and 4 represents a 34.84-percentage-point increase in observed satisfaction.

### 2. Customer Segment Opportunities

| Customer Segment | Low Wi-Fi Ratings |
|---|---:|
| Business travel / Business class | 19,141 |
| Personal travel / Economy | 12,633 |
| Business travel / Economy | 7,833 |
| Personal travel / Economy Plus | 1,760 |
| Business travel / Economy Plus | 1,314 |
| Personal travel / Business class | 989 |

Business travelers in Business class and personal travelers in Economy account for approximately 72.76% of all low Wi-Fi ratings in the analyzed training sample.

### 3. Statistical Analysis

A chi-square test of independence identified a statistically significant association between inflight Wi-Fi ratings and passenger satisfaction (chi-square = 24,816.15, 4 degrees of freedom, p < 0.001; minimum expected cell count = 4,770.74).

Cramér's V of 0.4962 indicates a substantial association between the two variables within the analyzed sample.

### 4. Predictive Modeling

Two regularized logistic regression models were developed to evaluate the incremental predictive contribution of Wi-Fi ratings. Both used the same training sample (100,801 records) and held-out test sample (25,163 records). Numerical predictors were median-imputed and standardized; categorical predictors were imputed and one-hot encoded. Preprocessing and model fitting were performed on the training sample. The saved notebook reports zero overlapping IDs between the original training and test files.

| Performance Metric | Without Wi-Fi | With Wi-Fi |
|---|---:|---:|
| Accuracy | 91.08% | 93.04% |
| Precision | 0.90 | 0.93 |
| Recall | 0.88 | 0.91 |
| F1 Score | 0.89 | 0.92 |
| ROC AUC | 0.97 | 0.98 |
| Log Loss | 0.23 | 0.19 |

Including Wi-Fi ratings improved reported test-set prediction accuracy by approximately 1.96 percentage points.

## Product Recommendations

- Investigate connectivity issues affecting business travelers in Business class.
- Evaluate Wi-Fi accessibility and service quality for Economy passengers.
- Monitor the distribution of Wi-Fi ratings alongside overall customer satisfaction.
- Conduct controlled product experiments to determine whether connectivity improvements produce measurable customer experience benefits.
- Incorporate operational connectivity metrics, including speed, availability and connection reliability, into future analysis.

## Technical Skills Demonstrated

- Python data cleaning and exploratory analysis
- Pandas and NumPy
- SQL aggregations, CTEs and window functions
- Customer segmentation and opportunity prioritization
- Statistical hypothesis testing
- Logistic regression and categorical feature encoding
- Model performance evaluation
- Tableau dashboard development
- Executive reporting and business recommendations

## Data Source and Limitations

This project uses the publicly available Kaggle Airline Passenger Satisfaction dataset. [Reference Kaggle notebook by Anubhav Goyal](https://www.kaggle.com/code/anubhavgoyal10/airline-passenger-satisfaction-knn) was used to locate the data; the Wi-Fi analysis notebook linked above is the separate portfolio analysis. The downloaded reference notebook is not original portfolio work. Dataset and reference-notebook redistribution permissions have not been independently verified.

The dataset contains unusually strong satisfaction patterns at certain Wi-Fi ratings. These patterns may reflect survey design, data construction or other unobserved factors and should be investigated before applying findings to real-world airline operations.

The models use post-flight survey information and are intended for retrospective analysis rather than pre-flight prediction. The simulator does not estimate a causal intervention effect, and it has no explicit Wi-Fi-by-segment interaction terms. Differences across segments can arise from differences in their survey profiles. The saved rating-5 adjusted odds ratio is approximately 1,168 relative to rating 3; this extreme estimate makes rating-5 scenario outputs especially unsuitable for operational extrapolation without further validation.

Saved notebook outputs report zero overlapping training/testing IDs. The published model-performance CSV agrees with the reported accuracy and ROC AUC. These are checks of saved outputs, not an independent rerun. Very large adjusted odds ratios and near-deterministic patterns in some segments warrant investigation for possible separation or dataset construction artifacts before operational use.

This analysis demonstrates statistical and predictive associations, not causal relationships. It is an independent portfolio project and does not represent official American Airlines data, conclusions or recommendations.
