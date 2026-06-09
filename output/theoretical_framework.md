# Theoretical Framework: Government Intervention Variables in County-Level Bidding Prediction

## 1. Introduction

This document establishes the theoretical foundations for incorporating government intervention variables into machine learning models for predicting county-level bidding outcomes in China. The framework integrates insights from Chinese political economy, institutional economics, and computational methods to create a theoretically grounded yet practically applicable modeling approach.

## 2. Theoretical Foundations

### 2.1 Promotion Tournament Theory

**Core Theory (Zhou Li'an, 2007, 2017)**

The promotion tournament theory provides the micro-foundation for understanding local government behavior in China. The central proposition is that Chinese local officials compete in a hierarchical tournament where promotion depends on relative economic performance.

**Formal Model:**

Let $P_{it}$ be the probability that official $i$ gets promoted at time $t$. The promotion probability is modeled as:

$$P_{it} = F\left(\beta_1 \cdot g_{it} + \beta_2 \cdot \Delta g_{it} + \beta_3 \cdot \mathbf{X}_{it} + \epsilon_{it}\right)$$

Where:
- $g_{it}$ = GDP growth rate in jurisdiction $i$ at time $t$
- $\Delta g_{it}$ = Growth rate improvement relative to predecessors
- $\mathbf{X}_{it}$ = Vector of other performance indicators (infrastructure, investment attraction)
- $\epsilon_{it}$ = Random shock
- $F(\cdot)$ = Logistic or probit function

**Implications for Bidding:**

Government intervention in bidding $\mathcal{I}_{ijt}$ for project $j$ is a function of the promotion incentive:

$$\mathcal{I}_{ijt} = h\left(\frac{\partial P_{it}}{\partial g_{it}}, \mathbf{Z}_{ijt}\right)$$

Where $\mathbf{Z}_{ijt}$ represents project characteristics and $\partial P_{it}/\partial g_{it}$ captures the marginal promotion benefit of growth.

**Key Proposition 1:** Government intervention intensity is positively correlated with:
- Proximity to promotion decision points (age, tenure)
- Economic performance gaps with competitors
- Visibility of project outcomes

### 2.2 Land Finance Theory

**Core Theory (Zhou Feizhou, 2012, 2015)**

Land finance theory explains local government revenue strategies post-1994 tax reform. Local governments maximize fiscal revenue through land-related mechanisms.

**Revenue Function:**

Local government fiscal revenue $R_t$ comprises:

$$R_t = R_t^{tax} + R_t^{land} + R_t^{transfer} + R_t^{other}$$

Where:
- $R_t^{tax}$ = Tax revenue (shared with central government)
- $R_t^{land}$ = Land conveyance fees and related revenues
- $R_t^{transfer}$ = Central government transfers
- $R_t^{other}$ = Other revenue sources

**Land Value Maximization:**

The optimization problem:

$$\max_{I_t} \sum_{t=0}^{T} \beta^t \left[R_t^{land}(I_t, V_t) - C(I_t)\right]$$

Subject to:
$$V_t = V_0 + \sum_{s=0}^{t} f(I_s, Z_s)$$

Where:
- $I_t$ = Infrastructure investment at time $t$
- $V_t$ = Land value at time $t$
- $C(I_t)$ = Cost of infrastructure investment
- $f(\cdot)$ = Land value appreciation function
- $Z_s$ = Other factors affecting land value

**Implications for Bidding:**

For infrastructure projects affecting land values, intervention intensity:

$$\mathcal{I}_{ijt} = \phi_0 + \phi_1 \cdot \frac{\partial V_t}{\partial I_{jt}} + \phi_2 \cdot \text{DebtPressure}_t + \mathbf{\Gamma}\mathbf{W}_{ijt}$$

Where:
- $\frac{\partial V_t}{\partial I_{jt}}$ = Marginal land value impact of project $j$
- $\text{DebtPressure}_t$ = Local government debt burden
- $\mathbf{W}_{ijt}$ = Control variables

**Key Proposition 2:** Government intervention is stronger for:
- Projects in high land-appreciation areas
- Projects by governments with higher debt pressure
- Projects that can be completed within official's tenure

### 2.3 Local State Corporatism

**Core Theory (Oi, 1992; Walder, 1995)**

Local governments operate as "corporations" with revenue and development interests. This creates distinctive intervention patterns.

**Government-Enterprise Relationship:**

The utility function of local government:

$$U_{gt} = \alpha \cdot R_t + (1-\alpha) \cdot G_t + \gamma \cdot \text{Employment}_t + \delta \cdot \text{Stability}_t$$

Where:
- $R_t$ = Fiscal revenue
- $G_t$ = GDP (affects promotion)
- Employment$_t$ = Employment level
- Stability$_t$ = Social stability indicators

**Intervention as Rational Behavior:**

Government intervention emerges from optimizing:

$$\max_{\mathbf{b}} U_{gt}(\mathbf{b}) - C_{intervention}(\mathbf{b})$$

Where $\mathbf{b}$ represents bidding outcomes the government can influence.

**Key Proposition 3:** Government intervention patterns reflect:
- Revenue maximization motives
- Local enterprise protection (contributing to local revenue/employment)
- Risk aversion (preference for known contractors)

## 3. Conceptual Framework for Government Intervention Variables

### 3.1 Taxonomy of Government Intervention

We categorize government intervention into three dimensions:

**Dimension 1: Intervention Mechanism**

$$\mathcal{I} = \{\mathcal{I}^{info}, \mathcal{I}^{admin}, \mathcal{I}^{implicit}\}$$

Where:
- $\mathcal{I}^{info}$ = Information-based intervention (preferential information access)
- $\mathcal{I}^{admin}$ = Administrative intervention (barriers, requirements)
- $\mathcal{I}^{implicit}$ = Implicit intervention (informal signals, relationships)

**Dimension 2: Intervention Target**

$$\mathcal{T} = \{\mathcal{T}^{entry}, \mathcal{T}^{price}, \mathcal{T}^{outcome}\}$$

Where:
- $\mathcal{T}^{entry}$ = Entry intervention (bidder qualification, restrictions)
- $\mathcal{T}^{price}$ = Price intervention (bid guidance, floor prices)
- $\mathcal{T}^{outcome}$ = Outcome intervention (evaluation criteria, winner selection)

**Dimension 3: Intervention Timing**

$$\mathcal{S} = \{\mathcal{S}^{pre}, \mathcal{S}^{during}, \mathcal{S}^{post}\}$$

Where:
- $\mathcal{S}^{pre}$ = Pre-bidding intervention (project design, information release)
- $\mathcal{S}^{during}$ = During-bidding intervention (bid modification, entry restrictions)
- $\mathcal{S}^{post}$ = Post-bidding intervention (contract renegotiation, performance requirements)

### 3.2 Operationalization of Government Intervention Variables

**Category A: Promotion Tournament Variables ($\mathbf{V}^{PT}$)**

$$\mathbf{V}^{PT} = \begin{pmatrix}
v_1^{PT} \\
v_2^{PT} \\
v_3^{PT} \\
v_4^{PT}
\end{pmatrix} = \begin{pmatrix}
\text{OfficialAge}_{ct} \\
\text{OfficialTenure}_{ct} \\
\text{GrowthGap}_{ct} \\
\text{YearToTurnover}_{ct}
\end{pmatrix}$$

Where:
- $v_1^{PT}$: Official age (approaching retirement → stronger intervention incentives)
- $v_2^{PT}$: Tenure in position (optimal intervention period)
- $v_3^{PT}$: Growth gap relative to competitors
- $v_4^{PT}$: Years until next personnel turnover

**Construction:**

$$v_3^{PT} = \frac{GDP_{ct} - \overline{GDP}_{region,t}}{\sigma_{GDP,t}}$$

**Category B: Land Finance Variables ($\mathbf{V}^{LF}$)**

$$\mathbf{V}^{LF} = \begin{pmatrix}
v_1^{LF} \\
v_2^{LF} \\
v_3^{LF} \\
v_4^{LF} \\
v_5^{LF}
\end{pmatrix} = \begin{pmatrix}
\text{LandRevenueRatio}_{ct} \\
\text{DebtRatio}_{ct} \\
\text{LandAppreciation}_{jt} \\
\text{ProjectLandImpact}_{jt} \\
\text{FiscalGap}_{ct}
\end{pmatrix}$$

Where:
- $v_1^{LF}$: Land revenue as share of total fiscal revenue
- $v_2^{LF}$: Local government debt-to-revenue ratio
- $v_3^{LF}$: Expected land appreciation in project area
- $v_4^{LF}$: Project's contribution to land value
- $v_5^{LF}$: Fiscal expenditure-revenue gap

**Construction:**

$$v_5^{LF} = \frac{\text{Expenditure}_{ct} - \text{Revenue}_{ct}}{\text{Revenue}_{ct}}$$

**Category C: Local Enterprise Protection Variables ($\mathbf{V}^{EP}$)**

$$\mathbf{V}^{EP} = \begin{pmatrix}
v_1^{EP} \\
v_2^{EP} \\
v_3^{EP} \\
v_4^{EP}
\end{pmatrix} = \begin{pmatrix}
\text{LocalBidderRatio}_{jt} \\
\text{LocalEntContrib}_{ct} \\
\text{EmploymentPressure}_{ct} \\
\text{SOEPreference}_{ct}
\end{pmatrix}$$

Where:
- $v_1^{EP}$: Ratio of local bidders in project
- $v_2^{EP}$: Local enterprise contribution to fiscal revenue
- $v_3^{EP}$: Local employment pressure
- $v_4^{EP}$: Policy preference for SOEs

**Category D: Administrative Capacity Variables ($\mathbf{V}^{AC}$)**

$$\mathbf{V}^{AC} = \begin{pmatrix}
v_1^{AC} \\
v_2^{AC} \\
v_3^{AC} \\
v_4^{AC}
\end{pmatrix} = \begin{pmatrix}
\text{TransparencyIndex}_{ct} \\
\text{RegulatoryQuality}_{ct} \\
\text{EProcurementUsage}_{ct} \\
\text{AntiCorruptionIntensity}_{ct}
\end{pmatrix}$$

Where:
- $v_1^{AC}$: Public procurement transparency score
- $v_2^{AC}$: Regulatory quality index
- $v_3^{AC}$: E-procurement platform usage rate
- $v_4^{AC}$: Anti-corruption campaign intensity

### 3.3 Composite Government Intervention Index

**Weighted Aggregation:**

The composite government intervention index:

$$GI_{jct} = \sum_{k} w_k \cdot \bar{v}_k^{(cat)}$$

Where $\bar{v}_k^{(cat)}$ is the normalized value of variable category $k$, and $w_k$ are weights determined by:

1. **Theory-driven weights**: Based on theoretical importance
2. **Data-driven weights**: Principal component analysis (PCA)
3. **Hybrid weights**: Combining theory and data

**Normalization:**

$$\bar{v}_i = \frac{v_i - \min(v_i)}{\max(v_i) - \min(v_i)}$$

**Alternative: Latent Variable Approach**

Using factor analysis:

$$GI_{jct}^* = \lambda_1 \mathbf{V}^{PT} + \lambda_2 \mathbf{V}^{LF} + \lambda_3 \mathbf{V}^{EP} + \lambda_4 \mathbf{V}^{AC} + \epsilon_{jct}$$

Where $GI^*$ is the latent intervention intensity.

## 4. Prediction Model Framework

### 4.1 Outcome Variables

We predict three outcome categories:

**1. Winning Bid Price ($Y_1$):**

$$Y_{1,jct} = \text{WinningBid}_{jct} / \text{EstimatedCost}_j$$

**2. Winning Bidder Characteristics ($Y_2$):**

$$Y_{2,jct} = \begin{cases}
1 & \text{if local bidder wins} \\
0 & \text{if non-local bidder wins}
\end{cases}$$

**3. Bid Efficiency ($Y_3$):**

$$Y_{3,jct} = \frac{\text{ActualCost}_j - \text{WinningBid}_j}{\text{ActualCost}_j}$$

### 4.2 Machine Learning Model

**General Specification:**

$$Y_{jct} = f(\mathbf{X}_{jct}, \mathbf{GI}_{jct}, \mathbf{Z}_{ct}, \theta) + \epsilon_{jct}$$

Where:
- $\mathbf{X}_{jct}$ = Project characteristics
- $\mathbf{GI}_{jct}$ = Government intervention variables
- $\mathbf{Z}_{ct}$ = County-level controls
- $\theta$ = Model parameters

**Model Choices:**

**1. Gradient Boosting (XGBoost):**

$$\hat{y} = \sum_{m=1}^{M} \eta \cdot T_m(\mathbf{x}, \mathbf{gi}, \mathbf{z})$$

Where $T_m$ are decision trees and $\eta$ is the learning rate.

**2. LightGBM:**

$$\mathcal{L}(\theta) = \sum_{i=1}^{N} l(y_i, \hat{y}_i) + \sum_{k=1}^{K} \Omega(f_k)$$

**3. Random Forest:**

$$\hat{y} = \frac{1}{B} \sum_{b=1}^{B} T_b(\mathbf{x}, \mathbf{gi}, \mathbf{z})$$

**4. Neural Network:**

$$\hat{y} = \sigma\left(W_2 \cdot \text{ReLU}(W_1 \cdot [\mathbf{x}, \mathbf{gi}, \mathbf{z}] + b_1) + b_2\right)$$

### 4.3 Heterogeneous Treatment Effects

**Conditional Average Treatment Effect (CATE):**

$$\tau(\mathbf{x}) = E[Y(1) - Y(0) | \mathbf{X} = \mathbf{x}]$$

Where $Y(1)$ is outcome with high intervention, $Y(0)$ is outcome with low intervention.

**Implementation:**

Using causal forests or meta-learners:

$$\hat{\tau}(\mathbf{x}) = \hat{\mu}_1(\mathbf{x}) - \hat{\mu}_0(\mathbf{x})$$

Where $\hat{\mu}_t(\mathbf{x}) = E[Y | \mathbf{X} = \mathbf{x}, T = t]$

### 4.4 Spatial Heterogeneity

**Spatial Durbin Model with ML:**

$$Y_{jct} = \rho W Y_{jct} + f(\mathbf{X}_{jct}, \mathbf{GI}_{jct}) + W \mathbf{X}_{jct} \gamma + \alpha_c + \epsilon_{jct}$$

Where:
- $W$ = Spatial weight matrix
- $\rho$ = Spatial autoregressive coefficient
- $\alpha_c$ = County fixed effects

**Regional Interaction Terms:**

$$Y_{jct} = f(\mathbf{X}_{jct}) + \sum_{r=1}^{R} \mathbf{1}[Region = r] \cdot g_r(\mathbf{GI}_{jct}) + \epsilon_{jct}$$

Where $g_r(\cdot)$ are region-specific functions of government intervention.

## 5. Interpretability Framework

### 5.1 SHAP Values for Economic Interpretation

**Shapley Additive Explanations:**

$$\phi_i = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!(|N|-|S|-1)!}{|N|!} [f(S \cup \{i\}) - f(S)]$$

**Economic Interpretation:**

For each government intervention variable $v_i^{cat}$:

$$\phi_i^{GI} = \text{Marginal contribution to prediction from variable } v_i$$

**Aggregation:**

- **Feature importance**: $\frac{1}{N} \sum_{j=1}^{N} |\phi_{ij}|$
- **Direction of effect**: $\frac{1}{N} \sum_{j=1}^{N} \phi_{ij}$
- **Interaction effects**: $\phi_{i,j}$ for variable pairs

### 5.2 Partial Dependence Plots

**Partial Dependence Function:**

$$PD_i(v_i) = E_{\mathbf{V}_{-i}}[f(v_i, \mathbf{V}_{-i})] = \frac{1}{N} \sum_{j=1}^{N} f(v_i, \mathbf{v}_{j,-i})$$

**Interpretation:**

Shows the average marginal effect of government intervention variable $v_i$ on prediction, holding other variables constant.

### 5.3 Counterfactual Analysis

**What-if Scenarios:**

$$\Delta Y = f(\mathbf{X}, \mathbf{GI}^*, \mathbf{Z}) - f(\mathbf{X}, \mathbf{GI}, \mathbf{Z})$$

Where $\mathbf{GI}^*$ represents counterfactual intervention levels.

**Policy Simulation:**

Example: What if transparency increases by 1 standard deviation?

$$\Delta Y = f(\mathbf{X}, v_1^{AC} + \sigma_{v_1}, \mathbf{Z}) - f(\mathbf{X}, v_1^{AC}, \mathbf{Z})$$

## 6. Empirical Strategy

### 6.1 Data Structure

**Panel Data:**

$$\{(Y_{jct}, \mathbf{X}_{jct}, \mathbf{GI}_{ct}, \mathbf{Z}_{ct})\}_{j=1,c=1,t=1}^{J,C,T}$$

- Cross-sectional dimension: Projects $j$ in counties $c$
- Time dimension: Years $t$
- Hierarchical structure: Projects nested in counties

### 6.2 Identification Strategy

**Fixed Effects:**

$$Y_{jct} = f(\mathbf{X}_{jct}, \mathbf{GI}_{ct}) + \alpha_c + \gamma_t + \epsilon_{jct}$$

Where:
- $\alpha_c$ = County fixed effects (time-invariant county characteristics)
- $\gamma_t$ = Year fixed effects (common time trends)

**Instrumental Variables (for causal claims):**

Potential instruments for government intervention:

$$IV_1 = \text{Distance to provincial capital}$$
$$IV_2 = \text{Historical fiscal dependence}$$
$$IV_3 = \text{Rotation of county officials}$$

**First Stage:**

$$\mathbf{GI}_{ct} = \pi_0 + \pi_1 IV_{ct} + \mathbf{W}_{ct}\pi_2 + \eta_{ct}$$

**Second Stage (ML-assisted):**

$$Y_{jct} = f(\mathbf{X}_{jct}, \widehat{\mathbf{GI}}_{ct}) + \epsilon_{jct}$$

### 6.3 Model Validation

**Cross-Validation Strategy:**

Given spatial and temporal structure:

1. **Temporal CV**: Train on $t \leq T^*$, test on $t > T^*$
2. **Spatial CV**: Leave-one-region-out cross-validation
3. **Combined**: Leave-one-region-one-period-out

**Performance Metrics:**

For regression ($Y_1$):
- RMSE: $\sqrt{\frac{1}{N}\sum_i (y_i - \hat{y}_i)^2}$
- MAE: $\frac{1}{N}\sum_i |y_i - \hat{y}_i|$
- $R^2$: $1 - \frac{\sum_i(y_i-\hat{y}_i)^2}{\sum_i(y_i-\bar{y})^2}$

For classification ($Y_2$):
- Accuracy, Precision, Recall, F1-score
- AUC-ROC

**Economic Significance:**

Beyond predictive accuracy, evaluate:
- Policy relevance of identified patterns
- Consistency with theoretical predictions
- Practical implications for procurement reform

## 7. Theoretical Predictions for Empirical Testing

### 7.1 Main Hypotheses

**H1 (Promotion Tournament):** Government intervention intensity increases with:
- Official age approaching retirement age
- Tenure in optimal intervention period (3-6 years)
- Larger growth gaps with competitors
- Proximity to personnel turnover events

**H2 (Land Finance):** Government intervention intensity increases with:
- Higher land revenue dependency
- Higher debt ratios
- Greater project impact on land values
- Larger fiscal gaps

**H3 (Local Protection):** Government intervention favors:
- Local bidders over non-local bidders
- SOEs over private enterprises
- Enterprises contributing to local fiscal revenue

**H4 (Institutional Constraints):** Government intervention intensity decreases with:
- Higher transparency scores
- Greater e-procurement adoption
- Stronger anti-corruption campaigns
- Better regulatory quality

### 7.2 Effect Heterogeneity

**H5 (Regional Heterogeneity):** Intervention effects vary by:
- Coastal vs. inland regions
- Rich vs. poor counties
- Industrial vs. agricultural counties

**H6 (Project Heterogeneity):** Intervention effects vary by:
- Project size (larger projects → more intervention)
- Project type (infrastructure vs. services)
- Visibility (high-profile vs. routine projects)

**H7 (Temporal Heterogeneity):** Intervention patterns evolve with:
- Reform periods (pre/post 2014 procurement law revision)
- Anti-corruption campaign phases
- Economic cycle stages

## 8. Limitations and Extensions

### 8.1 Data Limitations

- **Unobservable intervention**: Some intervention mechanisms are informal and not directly measurable
- **Measurement error**: Proxies for intervention variables may be imperfect
- **Selection**: Observed projects may be non-randomly selected

### 8.2 Identification Challenges

- **Endogeneity**: Government intervention and bidding outcomes jointly determined
- **Omitted variables**: Unobserved factors affecting both intervention and outcomes
- **Reverse causality**: Bidding patterns may influence future intervention

### 8.3 Theoretical Extensions

**Dynamic Extension:**

$$GI_{ct} = g(GI_{c,t-1}, \mathbf{V}_{ct}, \mathbf{\xi}_{ct})$$

**Network Extension:**

Incorporate bidder-government relationship networks:

$$GI_{jct}^{network} = h(\mathbf{N}_{jt})$$

Where $\mathbf{N}_{jt}$ captures network connections.

**Behavioral Extension:**

Incorporate bounded rationality:

$$GI_{jct}^{behavioral} = GI_{jct}^* + \epsilon_{behavioral}$$

Where $\epsilon_{behavioral}$ captures systematic behavioral biases.

## 9. Conclusion

This theoretical framework provides a rigorous foundation for incorporating government intervention variables into machine learning models for Chinese county-level bidding prediction. The framework:

1. **Grounds variables in established theories** (promotion tournament, land finance, local state corporatism)

2. **Provides operational definitions** for measuring government intervention

3. **Specifies prediction models** with clear economic interpretation

4. **Establishes interpretability methods** for policy-relevant insights

5. **Addresses identification challenges** in causal inference

The integration of Chinese political economy theories with computational methods contributes to both the computational economics literature (by introducing institutionally grounded variables) and the China studies literature (by providing quantitative tools for analyzing government behavior).

---

## Appendix A: Variable Construction Details

### A.1 Promotion Tournament Variables

| Variable | Formula | Data Source |
|----------|---------|-------------|
| OfficialAge | Age in years | Personnel records |
| OfficialTenure | Years in position | Personnel records |
| GrowthGap | $(GDP_{ct} - \bar{GDP}_t)/\sigma_t$ | Statistical yearbooks |
| YearToTurnover | Planned turnover year - current year | Personnel records |

### A.2 Land Finance Variables

| Variable | Formula | Data Source |
|----------|---------|-------------|
| LandRevenueRatio | Land revenue / Total fiscal revenue | Fiscal yearbooks |
| DebtRatio | Total debt / Fiscal revenue | Debt statistics |
| LandAppreciation | $\Delta \text{LandPrice}_t / \text{LandPrice}_{t-1}$ | Land transaction data |
| FiscalGap | (Expenditure - Revenue) / Revenue | Fiscal yearbooks |

### A.3 Administrative Capacity Variables

| Variable | Formula | Data Source |
|----------|---------|-------------|
| TransparencyIndex | Composite score | China Government Procurement Network |
| EProcurementUsage | E-tenders / Total tenders | Procurement platforms |
| AntiCorruptionIntensity | Cases prosecuted / 10,000 officials | Procuratorate reports |

## Appendix B: Model Selection Criteria

### B.1 Information Criteria

$$AIC = 2k - 2\ln(\hat{L})$$
$$BIC = k\ln(n) - 2\ln(\hat{L})$$

### B.2 Cross-Validation

$$CV_{(k)} = \frac{1}{k}\sum_{i=1}^{k} MSE_i$$

### B.3 Ensemble Weights

$$w_m = \frac{\exp(-\gamma \cdot MSE_m)}{\sum_{m'}\exp(-\gamma \cdot MSE_{m'})}$$

---

*Last Updated: June 2026*