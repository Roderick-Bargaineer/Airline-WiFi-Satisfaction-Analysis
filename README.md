# Airline-WiFi-Satisfaction-Analysis
Customer product analysis evaluating inflight Wi-Fi, passenger satisfaction, customer segmentation and predictive modeling using Python, SQL and Tableau.
# Inflight Wi-Fi & Customer Experience Analysis

**Author:** Roderick Bargaineer  
**Tools:** Python | SQL | DuckDB | Tableau | Scikit-learn  
**Focus:** Customer Product Analytics, Passenger Satisfaction & Predictive Modeling

## Project Overview

This independent portfolio project evaluates the relationship between inflight Wi-Fi service quality and overall passenger satisfaction. The analysis identifies customer segments with product improvement opportunities and measures the incremental predictive value of inflight connectivity ratings.

## Business Objectives

- Evaluate the relationship between Wi-Fi ratings and passenger satisfaction.
- Identify differences between business and leisure travelers.
- Prioritize customer segments for potential connectivity improvements.
- Measure the predictive contribution of Wi-Fi ratings using logistic regression.
- Communicate actionable insights through an executive dashboard.

## Executive Dashboard

![Inflight Wi-Fi Dashboard](wifi_dashboard.png)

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

A chi-square test of independence identified a statistically significant association between inflight Wi-Fi ratings and passenger satisfaction.

Cramér's V of 0.4962 indicates a substantial association between the two variables within the analyzed sample.

### 4. Predictive Modeling

Two regularized logistic regression models were developed to evaluate the incremental predictive contribution of Wi-Fi ratings.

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

This project uses the publicly available Kaggle Airline Passenger Satisfaction dataset.

The dataset contains unusually strong satisfaction patterns at certain Wi-Fi ratings. These patterns may reflect survey design, data construction or other unobserved factors and should be investigated before applying findings to real-world airline operations.

The models use post-flight survey information and are intended for retrospective analysis rather than pre-flight prediction.

Final training/testing overlap and reproducibility checks should be completed before operational use.

This analysis demonstrates statistical and predictive associations, not causal relationships. It is an independent portfolio project and does not represent official American Airlines data, conclusions or recommendations.
