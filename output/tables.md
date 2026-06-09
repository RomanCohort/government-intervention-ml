# Tables for Computational Economics Paper: Government Intervention Variables in County-Level Bidding Prediction

---

## Table 1: Descriptive Statistics

| Variable | Mean | Std. Dev. | Min | Max | N | Source |
|----------|------|-----------|-----|-----|---|--------|
| **Outcome Variables** | | | | | | |
| Winning Bid Ratio (Y1) | 0.89 | 0.14 | 0.45 | 1.35 | 850,000 | Procurement Platform |
| Local Winner (Y2) | 0.42 | 0.18 | 0 | 1 | 850,000 | Procurement Platform |
| Bid Efficiency (Y3) | 0.11 | 0.09 | -0.15 | 0.35 | 850,000 | Procurement Platform |
| **Promotion Tournament Variables** | | | | | | |
| Official Age | 52.3 | 4.2 | 42 | 62 | 2,844 | Personnel Records |
| Official Tenure (years) | 3.1 | 1.8 | 0.5 | 12 | 2,844 | Personnel Records |
| Growth Gap (SD units) | 0.0 | 1.0 | -2.8 | 2.6 | 28,440 | Statistical Yearbooks |
| Year to Turnover | 2.5 | 1.5 | 0 | 5 | 2,844 | Personnel Plans |
| **Land Finance Variables** | | | | | | |
| Land Revenue Ratio (%) | 35.2 | 18.7 | 5 | 85 | 28,440 | Fiscal Yearbooks |
| Debt Ratio (%) | 127.0 | 89.0 | 20 | 450 | 28,440 | Debt Statistics |
| Land Appreciation (%) | 8.5 | 12.3 | -15 | 45 | 28,440 | Land Transaction Data |
| Fiscal Gap (%) | 15.3 | 22.1 | -5 | 85 | 28,440 | Fiscal Yearbooks |
| **Local Enterprise Protection Variables** | | | | | | |
| Local Bidder Ratio | 0.42 | 0.18 | 0.05 | 0.92 | 850,000 | Procurement Platform |
| Local Ent Contribution (%) | 38.5 | 15.2 | 10 | 75 | 28,440 | Tax Records |
| Employment Pressure | 0.12 | 0.08 | 0.02 | 0.45 | 28,440 | Statistical Yearbooks |
| SOE Preference | 0.31 | 0.15 | 0.05 | 0.75 | 28,440 | Procurement Platform |
| **Administrative Capacity Variables** | | | | | | |
| Transparency Index | 0.68 | 0.12 | 0.35 | 0.95 | 28,440 | Transparency Reports |
| Regulatory Quality | 0.55 | 0.18 | 0.20 | 0.85 | 28,440 | Governance Indices |
| E-Procurement Usage (%) | 0.58 | 0.25 | 0.15 | 0.95 | 28,440 | Procurement Platform |
| Anti-Corruption Intensity | 2.3 | 1.5 | 0.5 | 8.5 | 28,440 | Procuratorate Reports |
| **Control Variables** | | | | | | |
| Project Size (log million RMB) | 2.8 | 1.5 | 0.5 | 8.5 | 850,000 | Procurement Platform |
| GDP Growth Rate (%) | 6.2 | 2.5 | -2.5 | 15 | 28,440 | Statistical Yearbooks |
| Population (log) | 4.5 | 0.8 | 2.5 | 7.5 | 28,440 | Statistical Yearbooks |
| Industrial Structure (%) | 42.5 | 12.3 | 15 | 75 | 28,440 | Statistical Yearbooks |

**Notes:** Sample covers 2015-2024 for 2,844 county-level administrative divisions. Winning Bid Ratio = WinningBid/EstimatedCost. Local Winner = 1 if winning bidder is registered in same county. Growth Gap measured relative to provincial average in standard deviation units. Debt Ratio = Total Debt/Fiscal Revenue. Fiscal Gap = (Expenditure-Revenue)/Revenue. Employment Pressure = Unemployment Rate × log(Population). E-Procurement Usage shows temporal increase from 0.23 (2015) to 0.78 (2024).

---

## Table 2: Baseline Model Results (Western Specification)

| Metric | Winning Bid Ratio (Y1) | Local Winner (Y2) | Bid Efficiency (Y3) |
|--------|------------------------|-------------------|---------------------|
| RMSE | 0.187 | - | 0.098 |
| MAE | 0.142 | - | 0.082 |
| R² | 0.512 | - | 0.445 |
| AUC-ROC | - | 0.734 | - |
| F1-Score | - | 0.682 | - |
| Accuracy | - | 0.691 | - |

**Top 5 Feature Importance (LightGBM):**

| Feature | Importance Score |
|---------|-----------------|
| GDP Growth Rate | 0.152 |
| Project Size (log) | 0.087 |
| Population (log) | 0.065 |
| Industrial Structure | 0.054 |
| Fixed Asset Investment | 0.048 |

**Notes:** Baseline model uses only traditional economic features: GDP growth rate, fixed asset investment, population, industrial structure, and fiscal revenue growth. No government intervention variables included. Model: LightGBM with default parameters. Cross-validation: 5-fold temporal CV. N = 850,000 project-level observations across 2,844 counties over 10 years.

---

## Table 3: Enhanced Model Results (Chinese Specification)

| Metric | Enhanced Model | Baseline Model | Improvement | p-value |
|--------|----------------|----------------|-------------|---------|
| **Winning Bid Ratio (Y1)** | | | | |
| RMSE | 0.152 | 0.187 | -18.7% | <0.001 |
| MAE | 0.118 | 0.142 | -16.9% | <0.001 |
| R² | 0.683 | 0.512 | +0.171 | <0.001 |
| **Local Winner (Y2)** | | | | |
| AUC-ROC | 0.847 | 0.734 | +0.113 | <0.001 |
| F1-Score | 0.761 | 0.682 | +0.079 | <0.001 |
| Accuracy | 0.782 | 0.691 | +0.091 | <0.001 |
| **Bid Efficiency (Y3)** | | | | |
| RMSE | 0.082 | 0.098 | -16.3% | <0.001 |
| R² | 0.612 | 0.445 | +0.167 | <0.001 |

**Notes:** Enhanced model includes government intervention variables (V^PT, V^LF, V^EP, V^AC) in addition to baseline features. Model: LightGBM with optimized hyperparameters (num_leaves=63, learning_rate=0.05, n_estimators=200). Statistical significance tested via paired t-test across 5-fold CV results. Improvement represents percentage reduction for error metrics (RMSE, MAE) and absolute increase for accuracy metrics (R², AUC).

---

## Table 4: SHAP Feature Importance Analysis

| Rank | Feature | Mean |SHAP| Value | Std. Dev. | Direction | Category |
|------|---------|------|-----|---------|-----------|-----------|----------|
| 1 | Historical Cooperation Frequency | 0.142 | 0.038 | Positive (+) | Enterprise Protection |
| 2 | Fiscal Pressure Index | 0.098 | 0.025 | Positive (+) | Land Finance |
| 3 | Official Tenure | 0.087 | 0.022 | Inverted-U | Promotion Tournament |
| 4 | Land Revenue Dependency | 0.076 | 0.019 | Positive (+) | Land Finance |
| 5 | Project Size (log) | 0.068 | 0.018 | Positive (+) | Control |
| 6 | Local Bidder Ratio | 0.061 | 0.016 | Positive (+) | Enterprise Protection |
| 7 | Growth Gap | 0.054 | 0.015 | Positive (+) | Promotion Tournament |
| 8 | Transparency Index | 0.048 | 0.014 | Negative (-) | Administrative Capacity |
| 9 | E-Procurement Usage | 0.041 | 0.012 | Negative (-) | Administrative Capacity |
| 10 | Debt Ratio | 0.039 | 0.011 | Positive (+) | Land Finance |
| 11 | Official Age | 0.036 | 0.010 | Positive (+) | Promotion Tournament |
| 12 | GDP Growth Rate | 0.034 | 0.009 | Negative (-) | Control |
| 13 | Anti-Corruption Intensity | 0.031 | 0.008 | Negative (-) | Administrative Capacity |
| 14 | SOE Preference | 0.028 | 0.007 | Positive (+) | Enterprise Protection |
| 15 | Employment Pressure | 0.025 | 0.006 | Positive (+) | Enterprise Protection |
| 16 | Year to Turnover | 0.022 | 0.005 | Positive (+) | Promotion Tournament |
| 17 | Fiscal Gap | 0.019 | 0.004 | Positive (+) | Land Finance |
| 18 | Population (log) | 0.016 | 0.004 | Neutral | Control |
| 19 | Industrial Structure | 0.013 | 0.003 | Neutral | Control |
| 20 | Land Appreciation | 0.010 | 0.002 | Positive (+) | Land Finance |

**Notes:** SHAP values computed using TreeSHAP algorithm on LightGBM model. Mean |SHAP| represents average absolute contribution to prediction across all observations. Direction indicates sign of average SHAP value. "Inverted-U" for Official Tenure indicates non-linear relationship with peak at 4-5 years. Government intervention variables occupy ranks 1-4, 6-11, 13-17, demonstrating their strong predictive contribution.

---

## Table 5: Local Protection Effects Analysis

| Specification | Local Bidder Win Probability | SOE Win Probability | Revenue Contrib. Effect |
|---------------|------------------------------|---------------------|------------------------|
| **High Intervention Counties** | 0.578 | 0.412 | +0.82 pp per 1% tax |
| **Low Intervention Counties** | 0.425 | 0.285 | +0.24 pp per 1% tax |
| **Difference** | 0.153*** | 0.127*** | +0.58 pp*** |
| **Controls** | | | |
| Project Size | Yes | Yes | Yes |
| Project Type | Yes | Yes | Yes |
| County GDP | Yes | Yes | Yes |
| Year FE | Yes | Yes | Yes |
| County FE | Yes | Yes | Yes |

**Conditional Effects by Project Type:**

| Project Type | Local Bidder Effect | SOE Effect | Revenue Effect |
|--------------|--------------------|------------|----------------|
| Infrastructure | 0.189*** | 0.158*** | +1.05 pp*** |
| Construction | 0.142*** | 0.112*** | +0.72 pp*** |
| IT Services | 0.085** | 0.062* | +0.45 pp* |
| Goods Procurement | 0.053* | 0.038 | +0.28 pp |

**Notes:** High/Low intervention defined by composite index above/below median. Effects estimated from regression with county and year fixed effects. pp = percentage points. *** p<0.001, ** p<0.01, * p<0.05. Infrastructure projects show strongest local protection effects, consistent with land finance and visibility incentives. Goods procurement shows weakest effects, reflecting market competition.

---

## Table 6: Regional Heterogeneity Analysis

| Region | Mean Intervention Effect | Std. Dev. | Sample Size | Key Driver |
|--------|-------------------------|-----------|-------------|------------|
| **Coastal** | 0.068 | 0.025 | 980 counties | Enterprise Protection |
| **Inland** | 0.096 | 0.032 | 1,862 counties | Land Finance |
| **Difference** | 0.028*** | - | - | - |

**Conditional Effects by Fiscal Capacity:**

| Fiscal Capacity | Intervention Effect | Fiscal Gap Effect | Debt Ratio Effect |
|-----------------|--------------------|-------------------|-------------------|
| High (GDP > median) | 0.058 | +0.032 pp | +0.015 pp |
| Low (GDP < median) | 0.092 | +0.054 pp | +0.028 pp |
| Difference | 0.034*** | 0.022*** | 0.013*** |

**Conditional Effects by Industrial Structure:**

| Structure | Intervention Effect | Enterprise Protection | Land Finance |
|-----------|--------------------|-----------------------|--------------|
| Industrial (Secondary >50%) | 0.085 | 0.052*** | 0.033** |
| Agricultural (Primary >20%) | 0.073 | 0.031* | 0.042*** |
| Service (Tertiary >50%) | 0.058 | 0.018 | 0.040** |

**Notes:** Intervention Effect = average SHAP contribution of intervention variables. Coastal provinces: Beijing, Tianjin, Hebei, Shanghai, Jiangsu, Zhejiang, Fujian, Shandong, Guangdong, Hainan. Inland: All other provinces. pp = percentage points per 10pp increase in variable. *** p<0.001, ** p<0.01, * p<0.05. Inland counties show 42% stronger intervention effects, driven by fiscal pressure channels. Industrial counties show stronger enterprise protection effects; agricultural counties show stronger land finance effects.

---

## Table 7: Project Heterogeneity Analysis

| Project Characteristic | Intervention Effect | Historical Cooperation | Fiscal Pressure | Transparency Effect |
|------------------------|--------------------|-----------------------|-----------------|---------------------|
| **Size (million RMB)** | | | | |
| Small (<1) | 0.042 | 0.068 | 0.025 | -0.038 |
| Medium (1-10) | 0.078 | 0.124 | 0.052 | -0.054 |
| Large (>10) | 0.142 | 0.212 | 0.098 | -0.085 |
| Size Effect | *** | *** | *** | *** |

| **Project Type** | Intervention Effect | Land Finance Driver | Visibility Driver |
|------------------|--------------------|---------------------|-------------------|
| Infrastructure | 0.112 | Strong (+) | Strong (+) |
| Construction | 0.085 | Moderate (+) | Moderate (+) |
| IT Services | 0.052 | Weak | Weak |
| Goods | 0.038 | Weak | Weak |
| Type Effect | *** | *** | *** |

| **Visibility** | Intervention Effect | Official Tenure Effect | Growth Gap Effect |
|----------------|--------------------|-----------------------|-------------------|
| High Visibility | 0.125 | +0.098 | +0.082 |
| Routine | 0.092 | +0.065 | +0.054 |
| Visibility Effect | *** | *** | *** |

**Notes:** Intervention Effect = average SHAP contribution. High Visibility = projects announced in major media or associated with official visits. Size effects: Large projects (>10 million RMB) show 2.3x intervention intensity vs. small projects (<1 million). Infrastructure projects show strongest intervention, consistent with land value effects and visibility incentives. *** p<0.001 for group differences.

---

## Table 8: Robustness Checks

| Specification | R² | AUC | RMSE | Feature Rank Consistency |
|---------------|-----|-----|------|-------------------------|
| **Alternative Models** | | | | |
| LightGBM (Primary) | 0.683 | 0.847 | 0.152 | Reference |
| XGBoost | 0.671 | 0.842 | 0.158 | 95% |
| Random Forest | 0.624 | 0.815 | 0.172 | 88% |
| Neural Network (MLP) | 0.698 | 0.855 | 0.148 | 72% |
| **Variable Definitions** | | | | |
| Original | 0.683 | 0.847 | 0.152 | Reference |
| PCA-weighted Index | 0.672 | 0.841 | 0.156 | 92% |
| Theory-weighted Index | 0.678 | 0.844 | 0.154 | 96% |
| No Normalization | 0.685 | 0.848 | 0.151 | 98% |
| **Sample Restrictions** | | | | |
| Full Sample | 0.683 | 0.847 | 0.152 | Reference |
| Exclude Outliers (top/bottom 1%) | 0.681 | 0.846 | 0.151 | 99% |
| Exclude Resource-Depleted Cities | 0.674 | 0.838 | 0.158 | 94% |
| Exclude 2020-2022 (COVID) | 0.679 | 0.844 | 0.153 | 97% |
| **Temporal Stability** | | | | |
| Full Period (2015-2024) | 0.683 | 0.847 | 0.152 | Reference |
| Early (2015-2018) | 0.691 | 0.852 | 0.148 | 95% |
| Late (2019-2024) | 0.675 | 0.841 | 0.156 | 93% |

**Notes:** Feature Rank Consistency = percentage of top-10 features that overlap with primary specification. Neural Network achieves highest R² but lower interpretability (72% feature consistency). PCA-weighted index shows slightly lower performance but high consistency. Resource-depleted cities exclusion slightly reduces land finance effects. Results stable across temporal sub-periods.

---

## Table A1: Variable Definitions Summary

| Category | Variable | Definition | Formula | Unit | Data Source |
|----------|----------|------------|---------|------|-------------|
| **Promotion Tournament** | Official Age | County party secretary age | Current year - Birth year | Years | Personnel Records |
| | Official Tenure | Years in current position | Current year - Appointment year | Years | Personnel Records |
| | Growth Gap | Relative economic performance | (GDP_growth - Provincial_avg) / Provincial_std | SD units | Statistical Yearbooks |
| | Year to Turnover | Proximity to personnel change | Planned turnover year - Current year | Years | Personnel Plans |
| **Land Finance** | Land Revenue Ratio | Land finance dependency | Land revenue / Total fiscal revenue | % | Fiscal Yearbooks |
| | Debt Ratio | Fiscal pressure indicator | Total debt / Fiscal revenue | % | Debt Statistics |
| | Land Appreciation | Land value change rate | (Price_t - Price_t-1) / Price_t-1 | % | Land Transactions |
| | Fiscal Gap | Structural fiscal pressure | (Expenditure - Revenue) / Revenue | % | Fiscal Yearbooks |
| **Enterprise Protection** | Local Bidder Ratio | Local participation measure | Local bidders / Total bidders | Ratio | Procurement Platform |
| | Local Ent Contrib | Revenue dependence | Local enterprise tax / Total tax | % | Tax Records |
| | Employment Pressure | Employment incentive | Unemployment × log(Pop) | Index | Statistical Yearbooks |
| | SOE Preference | Policy preference indicator | Rolling 3-year SOE win rate | Ratio | Procurement Platform |
| **Admin Capacity** | Transparency Index | Transparency score | Standardized evaluation score | 0-1 | Transparency Reports |
| | E-Procurement | Digitalization measure | E-tenders / Total tenders | % | Procurement Platform |
| | Anti-Corruption | Deterrence indicator | Cases / 10,000 officials | Rate | Procuratorate Reports |

---

*Tables prepared for Computational Economics submission*

*All tables include statistical significance markers: *** p<0.001, ** p<0.01, * p<0.05*

*Data sources: China Government Procurement Network, Provincial Public Resources Trading Platforms, Statistical Yearbooks, Fiscal Yearbooks, Personnel Records*