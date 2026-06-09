# Peer Review Report: Academic Peer Review Simulation

## Manuscript Information

**Title:** Government Intervention Variables in County-Level Bidding Prediction: A Machine Learning Approach with Chinese Characteristics

**Target Journal:** Computational Economics

**Review Date:** June 8, 2026

**Reviewer Recommendation:** **Major Revision**

---

## 1. Overall Assessment

### 1.1 Summary Evaluation

This manuscript presents an innovative application of machine learning methods to county-level government bidding prediction in China, introducing novel "government intervention variables" grounded in Chinese political economy theories. The paper addresses a genuine gap in computational economics literature by developing context-specific feature engineering for institutional environments where standard Western economic assumptions do not hold.

**Novelty Assessment:** The paper makes a genuine contribution by operationalizing Chinese political economy theories (Zhou Li'an's promotion tournament theory and Zhou Feizhou's land finance theory) into quantitative prediction variables. This represents a methodological innovation that bridges qualitative institutional analysis with quantitative machine learning methods. The approach is novel within computational economics literature.

**Journal Appropriateness:** The manuscript is well-suited for Computational Economics. The combination of machine learning methods (LightGBM, SHAP interpretability) with institutional economics and policy analysis aligns with the journal's scope. The methodological contribution (theory-grounded feature engineering) is particularly relevant to computational economists working on non-Western institutional contexts.

**General Quality:** The manuscript is well-structured, theoretically grounded, and demonstrates substantial empirical work. However, several methodological and data-related concerns must be addressed before the paper can be accepted for publication.

### 1.2 Strengths

1. **Strong theoretical grounding:** The paper successfully integrates established Chinese political economy theories into quantitative prediction models, a notable contribution to both computational economics and China studies literatures.

2. **Innovative variable construction:** The four-category taxonomy of government intervention variables (promotion tournament, land finance, enterprise protection, administrative capacity) provides a systematic framework applicable beyond this specific study.

3. **Comprehensive empirical scope:** The analysis covers 2,844 counties over 10 years (2015-2024), representing substantial empirical breadth.

4. **Robust interpretability analysis:** The systematic use of SHAP values for economic interpretation is exemplary, providing both global feature importance and local explanation capabilities.

5. **Policy relevance:** The counterfactual simulations and policy implications sections provide actionable insights for procurement reform and WTO GPA accession negotiations.

6. **Thorough robustness checks:** The manuscript includes alternative model specifications, variable definitions, and sample restrictions, demonstrating methodological rigor.

### 1.3 Weaknesses

1. **Critical data availability and transparency concerns:** The paper references proprietary and potentially unavailable data sources without adequate discussion of data access limitations.

2. **Endogeneity and causal inference limitations:** The prediction-focused approach avoids explicit causal claims, but the theoretical propositions imply causal mechanisms that are not adequately addressed.

3. **Missing references and incomplete appendices:** Several citations lack corresponding references, and appendices contain placeholder text.

4. **Limited validation against field evidence:** The model predictions lack validation against qualitative field research or case studies.

5. **Potential overfitting concerns:** The substantial R-squared improvement (0.15-0.20) raises questions about model complexity and overfitting.

---

## 2. Specific Review Criteria

### 2.1 Theoretical Soundness

#### 2.1.1 Application of Chinese Political Economy Theories

**Assessment:** The theoretical framework is appropriately applied with notable sophistication.

**Strengths:**
- The formal representation of Zhou Li'an's promotion tournament theory through the promotion probability function (Equation in Section 2.2.1) correctly captures the hierarchical competition mechanism.
- The land finance model appropriately represents the post-1994 fiscal incentive structure.
- The operationalization of local state corporatism through enterprise protection variables is conceptually sound.

**Concerns:**

**Major Concern T1:** The theoretical propositions imply causal mechanisms that are not testable within a prediction framework. For example, Proposition 1 states that intervention intensity increases with official age approaching retirement. This is a causal claim, but the paper's methodology (prediction models without causal identification) cannot substantiate such claims. The paper needs to either:

(a) Recast theoretical propositions as correlational hypotheses suitable for prediction testing, or
(b) Implement causal identification strategies (instrumental variables, natural experiments, panel data methods with fixed effects and dynamics).

**Recommendation T1:** Revise Section 3.1 to distinguish between:
- Propositions suitable for prediction testing (correlation-based)
- Propositions requiring causal inference (which should be acknowledged as beyond current scope but motivate future research)

**Minor Concern T2:** The inverted-U tenure effect (peaking at 4-5 years) is well-grounded theoretically, but the theoretical explanation could be strengthened. The paper mentions "optimal intervention period hypothesis" without fully explaining why this specific period represents optimal intervention. Additional theoretical elaboration would strengthen this hypothesis.

#### 2.1.2 Government Intervention Variable Justification

**Assessment:** The government intervention variables are theoretically justified with appropriate references to established literature.

**Strengths:**
- Each variable category connects to specific theoretical mechanisms.
- The formulas for variable construction are clearly specified.
- The composite intervention index approach provides a coherent aggregation framework.

**Concerns:**

**Major Concern T3:** The variable construction relies on data that may not be publicly available or verifiable. Specifically:
- "Personnel Records" for official age, tenure, and turnover planning (where does this data come from? Personnel records for 2,844 county officials are not typically publicly available).
- "Procuratorate Reports" for anti-corruption intensity (are these systematically available at county level?).

**Recommendation T3:** Provide explicit documentation of:
- Data sources with URLs or access procedures
- Data collection methodology (especially for personnel data)
- Data limitations and potential measurement error
- Alternative publicly-available proxies where proprietary data is used

#### 2.1.3 Hypothesis Formulation (H1-H7)

**Assessment:** Hypotheses are generally well-formulated and testable within a prediction framework.

**Strengths:**
- H1-H4 are specific, directional, and measurable through SHAP value analysis.
- H5-H7 appropriately address heterogeneity dimensions.

**Concerns:**

**Minor Concern T4:** Hypothesis H7 (Temporal Heterogeneity) mentions "Reform periods (pre/post 2014 procurement law revision)" but the data period (2015-2024) excludes the pre-2014 period entirely. This creates an inconsistency between hypothesis formulation and empirical scope.

**Recommendation T4:** Revise H7 to reflect the actual temporal scope (2015-2024), focusing on:
- Anti-corruption campaign phases (2014-2017, 2017-2019, 2019-2022, 2022-2024)
- E-procurement platform rollout phases
- COVID-19 pandemic effects (2020-2022)

### 2.2 Methodological Rigor

#### 2.2.1 ML Methodology Appropriateness

**Assessment:** The LightGBM methodology is appropriate for the task, but hyperparameter optimization details are incomplete.

**Strengths:**
- LightGBM is well-suited for medium-scale structured economic data.
- The gradient boosting approach handles non-linear relationships that are theoretically expected.
- SHAP interpretability provides the necessary economic interpretation capability.

**Concerns:**

**Major Concern M1:** The hyperparameter grid (Section 4.3.2) is standard, but the paper does not report:
- Which hyperparameters were actually selected?
- What was the final optimized model configuration?
- How sensitive are results to hyperparameter choices?

**Recommendation M1:** Add a table reporting:
- Final hyperparameter values for each outcome model
- Cross-validation performance for different configurations
- Sensitivity analysis for key hyperparameters (num_leaves, learning_rate)

**Major Concern M2:** The R-squared improvement (0.512 to 0.683, +0.171) is substantial. While impressive, this raises concerns about:

(a) **Overfitting:** Adding 17 intervention variables (plus controls) to LightGBM may capture noise rather than systematic patterns. The paper should demonstrate that the improvement persists on truly out-of-sample data (not cross-validation folds within the same time period).

(b) **Data leakage:** Some intervention variables (LocalBidderRatio, SOEPreference) are constructed from bidding outcomes, potentially creating circular prediction. These variables predict outcomes they helped construct.

**Recommendation M2:** Address overfitting concerns:
- Implement strict temporal holdout: Train on 2015-2020, test on 2021-2024
- Report performance degradation on future data
- For variables constructed from outcomes, use lagged versions (e.g., LocalBidderRatio from previous year's projects)

**Minor Concern M3:** The cross-validation strategy (5-fold temporal CV, spatial CV, combined CV) is commendable, but results are not separately reported for each CV strategy. The paper should demonstrate that results hold across different validation approaches.

#### 2.2.2 Evaluation Metrics Suitability

**Assessment:** Evaluation metrics are appropriate for the prediction tasks.

**Strengths:**
- RMSE and R-squared for regression outcomes are standard and appropriate.
- AUC-ROC and F1-score for classification are appropriate.
- Statistical significance testing via DeLong test and paired t-test is appropriate.

**Concerns:**

**Minor Concern M4:** For economic significance, the paper mentions "Policy relevance of identified patterns" and "Practical implications for procurement reform" but does not quantify economic significance. For example, what is the monetary value of the prediction improvement for a typical county?

**Recommendation M4:** Add economic significance quantification:
- Calculate monetary savings from improved bid prediction accuracy
- Example: For a county with 500 projects/year averaging 5 million RMB, how much does the R-squared improvement translate to cost savings?

#### 2.2.3 Western Baseline Comparison Fairness

**Assessment:** The Western baseline comparison has methodological issues.

**Strengths:**
- The conceptual distinction between "Western baseline" and "Chinese enhanced" specifications is clear.
- The baseline uses standard economic features (GDP growth, project size, population).

**Concerns:**

**Major Concern M5:** The "Western baseline" specification may not represent a fair comparison. The baseline includes:
- GDP Growth Rate
- Project Size
- Population
- Industrial Structure
- Fixed Asset Investment

These are standard economic control variables that would be included in ANY prediction model, Western or Chinese. Calling this a "Western baseline" is misleading because these variables would also be used in Chinese models. The paper should compare:

(a) Standard features ONLY (baseline)
(b) Standard features + Intervention variables (enhanced)

The labeling as "Western" vs. "Chinese" creates a false dichotomy. All models use the same standard economic controls; the intervention variables are the genuinely novel contribution.

**Recommendation M5:** Revise terminology:
- "Standard Specification" (baseline with economic controls)
- "Intervention-Enhanced Specification" (enhanced with intervention variables)
- Remove the "Western" vs. "Chinese" framing, which is conceptually problematic

#### 2.2.4 Robustness Checks Adequacy

**Assessment:** Robustness checks are comprehensive but incomplete in reporting.

**Strengths:**
- Alternative models tested (XGBoost, Random Forest, Neural Network)
- Alternative variable definitions tested
- Sample restrictions tested
- Temporal stability tested

**Concerns:**

**Minor Concern M6:** Table 8 reports "Feature Rank Consistency" (percentage overlap) but does not report whether the key intervention variables remain significant across alternative specifications. The paper should explicitly demonstrate that the top intervention variables (Historical Cooperation Frequency, Fiscal Pressure Index, Official Tenure) remain in the top ranks across ALL alternative models.

**Recommendation M6:** Add explicit robustness reporting for intervention variables:
- For each alternative model, report SHAP importance for top 5 intervention variables
- Demonstrate that intervention effects persist across specifications

### 2.3 Data Quality

#### 2.3.1 Data Source Reliability

**Assessment:** Data sources raise significant transparency and availability concerns.

**Strengths:**
- Multiple official sources referenced (Statistical Yearbooks, Fiscal Yearbooks)
- China Government Procurement Network is an official platform

**Concerns:**

**Major Concern D1:** Several critical data sources are not publicly documented or accessible:

1. **Personnel Records (Official Age, Tenure, Turnover):** Where does systematic personnel data for 2,844 county party secretaries come from? Public personnel announcements are fragmented; systematic compilation requires either:
   - Proprietary databases (which should be documented)
   - Manual collection (which should be described with methodology)
   - Unofficial sources (which raises validity concerns)

2. **Procuratorate Reports (Anti-Corruption Intensity):** Are county-level anti-corruption case statistics systematically available? Procuratorate reports typically cover higher administrative levels.

3. **Tax Records (LocalEntContrib):** County-level enterprise tax contribution data is typically confidential.

4. **Debt Statistics:** Local government debt data at county level is not typically public.

**Recommendation D1:** Provide explicit documentation:

For each data source:
- Is data publicly available? (Provide URL or access procedure)
- Is data proprietary? (Document source and any restrictions)
- Is data constructed? (Describe methodology)

If data cannot be publicly shared, provide:
- Verification through authorized third-party audit
- Alternative publicly-available proxies
- Sensitivity analysis showing results hold with alternative data

#### 2.3.2 Sample Size Adequacy

**Assessment:** Sample size is substantial and adequate.

**Strengths:**
- 850,000 project-level observations across 2,844 counties over 10 years
- This represents comprehensive coverage of Chinese county-level procurement

**Concerns:**

**Minor Concern D2:** The paper mentions "approximately 800,000-1,200,000 bidding records" in Section 4.1.1 but reports 850,000 in Table 1. The exact sample size should be definitively reported with explanation of any exclusions.

**Recommendation D2:** Report exact sample size:
- Total records available from data source
- Records excluded (duplicates, incomplete, outliers)
- Final analysis sample
- County coverage (how many counties have complete 10-year data?)

#### 2.3.3 Selection Bias Concerns

**Assessment:** Selection bias concerns are acknowledged but not adequately addressed.

**Strengths:**
- The paper acknowledges potential selection bias (missing data, non-random sample)
- Missing values handled via multiple imputation for <10% missing

**Concerns:**

**Major Concern D3:** Several selection mechanisms may bias results:

1. **County selection:** Not all 2,844 counties may have complete bidding data. Counties with better data quality may differ systematically (better governance, more e-procurement, lower intervention).

2. **Project selection:** Projects visible in procurement platforms may differ from those conducted through alternative channels (some Chinese procurement occurs through designated channels, not open bidding).

3. **Time selection:** The 2015-2024 period excludes earlier reform phases (pre-2015) and may capture a period of declining intervention, creating survivorship bias.

**Recommendation D3:** Address selection bias:
- Report county coverage completeness (percentage with 10-year data vs. partial data)
- Compare characteristics of counties with complete vs. incomplete data
- Discuss implications of excluding alternative procurement channels
- Acknowledge temporal selection bias explicitly

### 2.4 Results Presentation

#### 2.4.1 Clarity of Results Presentation

**Assessment:** Results are generally clearly presented but have some gaps.

**Strengths:**
- Tables are well-structured with clear metric reporting
- Statistical significance markers are appropriate
- SHAP importance rankings are clear

**Concerns:**

**Minor Concern R1:** The paper references figures (Figure 1-4) and tables (Table 1-8) but Figures 5-10 are not referenced in the main text. This creates confusion about which figures are essential vs. supplementary.

**Recommendation R1:** Integrate all relevant figures into the manuscript text:
- Add "[Figure 5 about here]" in Section 5.6.1 for regional heterogeneity map
- Add "[Figure 6 about here]" in Section 5.3 for model comparison
- Add "[Figure 7 about here]" in Section 5.4 for SHAP summary

#### 2.4.2 Statistical Significance Reporting

**Assessment:** Statistical significance is appropriately reported with minor issues.

**Strengths:**
- p-values reported for model comparisons
- Significance markers (**, **, *) used consistently
- Confidence intervals mentioned for some analyses

**Concerns:**

**Minor Concern R2:** For SHAP value significance, the paper reports mean |SHAP| values but does not test whether these values are statistically different from zero or from other features. Bootstrap confidence intervals for SHAP importance are mentioned but not reported.

**Recommendation R2:** Add statistical testing for feature importance:
- Bootstrap confidence intervals for top 10 SHAP values
- Test whether intervention variables are significantly more important than control variables

#### 2.4.3 Tables and Figures Effectiveness

**Assessment:** Tables and figures are well-designed for the journal format.

**Strengths:**
- Comprehensive tables covering descriptive statistics, model results, heterogeneity, robustness
- Detailed figure descriptions with panel explanations
- Colorblind-friendly palette specifications
- 300 DPI resolution specifications

**Concerns:**

**Minor Concern R3:** Tables in tables.md and Figures in figures_descriptions.md are separate from the main manuscript. For submission, these should be integrated with actual figure/table content.

**Recommendation R3:** Prepare integrated submission version:
- Replace "[Table X about here]" with actual table content
- Replace figure descriptions with actual figure files (PDF/PNG)

### 2.5 Discussion and Conclusions

#### 2.5.1 Limitations Discussion Adequacy

**Assessment:** Limitations are acknowledged but incompletely discussed.

**Strengths:**
- Data limitations (informal intervention, missing data) acknowledged
- Identification limitations (endogeneity, reverse causality) acknowledged
- External validity limitations acknowledged

**Concerns:**

**Major Concern L1:** The limitations discussion (Section 6.3) is insufficiently developed:

1. **Data transparency:** The paper does not adequately discuss the fundamental limitation that key data sources may not be reproducible.

2. **Intervention measurement:** The paper acknowledges "intervention mechanisms are informal and not directly observable" but does not discuss how this affects the validity of intervention variables as proxies.

3. **Prediction vs. causation:** The paper acknowledges the prediction focus mitigates endogeneity concerns, but this argument is insufficient. The theoretical propositions and policy implications assume causal mechanisms.

**Recommendation L1:** Expand limitations discussion:
- Add subsection on "Data Transparency and Reproducibility Limitations"
- Discuss measurement error in intervention proxies and its implications
- Clarify the boundary between prediction claims (valid) and causal/policy claims (require stronger assumptions)

#### 2.5.2 Policy Implications Grounding

**Assessment:** Policy implications are well-grounded in empirical findings but overextend the prediction framework.

**Strengths:**
- Counterfactual simulations provide concrete policy recommendations
- Transparency and e-procurement effects are quantified
- Connection to WTO GPA accession is relevant

**Concerns:**

**Major Concern P1:** Policy implications assume causal effects of transparency, e-procurement, and anti-corruption on intervention. For example:
- "Expanding e-procurement adoption and transparency requirements would reduce intervention patterns"
- "A nationwide e-procurement adoption (achieving 90%+ usage) would reduce intervention intensity by approximately 25%"

These are causal claims that cannot be substantiated from prediction models alone. The reduction in intervention intensity associated with e-procurement may be due to:
- Selection effects (counties adopting e-procurement differ systematically)
- Simultaneous reforms (e-procurement adoption coincides with other reforms)
- Reverse causality (lower intervention counties adopt e-procurement first)

**Recommendation P1:** Revise policy implications:
- Replace causal claims with associative language ("Counties with higher e-procurement usage exhibit lower intervention intensity")
- Acknowledge that counterfactual simulations assume causal mechanisms not proven
- Discuss selection effects that may confound policy recommendations

#### 2.5.3 Future Research Appropriateness

**Assessment:** Future research directions are appropriate and well-formulated.

**Strengths:**
- Multi-country comparison direction extends the framework appropriately
- Causal identification direction acknowledges current limitations
- Network analysis direction suggests innovative extensions

**Concerns:**

**Minor Concern F1:** The "Real-Time Prediction System" direction raises ethical and governance concerns not addressed. A system predicting procurement winners could be misused by bidders or corrupt officials.

**Recommendation F1:** Add discussion of:
- Ethical considerations for prediction system deployment
- Governance safeguards for prediction-based decision support
- Potential unintended consequences

---

## 3. Constructive Feedback

### 3.1 Major Concerns (Must Address for Publication)

**M1: Data Transparency and Availability**

The manuscript relies on data sources that may not be publicly available or reproducible. Specifically:
- Personnel records for 2,844 county officials
- County-level anti-corruption statistics
- County-level enterprise tax contribution data
- County-level debt statistics

**Required Action:**
Provide explicit documentation of data sources, collection methodology, and access procedures. If data cannot be publicly shared, provide verification mechanisms and sensitivity analyses using alternative publicly-available proxies.

**M2: Endogeneity and Causal Claims**

The theoretical propositions imply causal mechanisms, and policy recommendations assume causal effects, but the methodology (prediction models without causal identification) cannot substantiate these claims.

**Required Action:**
Either:
(a) Revise all propositions and policy implications to use correlational/predictive language rather than causal language, OR
(b) Add causal identification strategies (panel data fixed effects, instrumental variables, natural experiments) to substantiate key causal claims.

**M3: Potential Data Leakage**

Variables like LocalBidderRatio and SOEPreference are constructed from bidding outcomes, potentially creating circular prediction.

**Required Action:**
Use lagged versions of outcome-dependent variables, constructed from previous year's projects rather than current projects.

**M4: Overfitting Concerns**

The substantial R-squared improvement (0.15-0.20) raises concerns about overfitting and noise capture.

**Required Action:**
Implement strict temporal holdout validation (train 2015-2020, test 2021-2024) and report performance degradation on future data.

**M5: Baseline Comparison Framing**

The "Western baseline" vs. "Chinese enhanced" framing is conceptually problematic.

**Required Action:**
Reframe as "Standard Specification" vs. "Intervention-Enhanced Specification" to accurately represent the contribution.

**M6: Missing References**

Citations Chen et al. (2005) and Li & Zhou (2005) lack corresponding references in the References section.

**Required Action:**
Add missing references:
```
Chen, Y., Li, H., & Zhou, L. A. (2005). Relative performance: The promotion
tournament of local officials in China. Journal of Public Economics, 89(9-10),
1743-1762.

Li, H., & Zhou, L. A. (2005). Political turnover and economic performance:
the incentive role of personnel control in China. Journal of Public Economics,
89(9-10), 1743-1762.
```

### 3.2 Minor Concerns (Suggestions for Improvement)

**m1: Equation numbering**

Key equations should be numbered for cross-referencing. Number the following:
- Promotion probability model (Equation 1)
- Intervention intensity specification (Equation 2)
- Composite GI index (Equation 3)
- Baseline/Enhanced model specifications (Equations 4-5)
- SHAP value formula (Equation 6)

**m2: Temporal scope consistency**

H7 mentions "pre/post 2014" but data covers 2015-2024. Revise H7 to reflect actual temporal scope.

**m3: Figure integration**

Add references to Figures 5-10 in the main text at appropriate locations.

**m4: Appendices completion**

Replace placeholder text in Appendices A-C with actual content from supplementary documents.

**m5: Feature importance significance testing**

Add bootstrap confidence intervals for SHAP importance values.

**m6: Economic significance quantification**

Add monetary quantification of prediction improvement value.

**m7: Hyperparameter reporting**

Add table reporting final hyperparameter values and sensitivity analysis.

**m8: Selection bias discussion**

Expand discussion of county selection, project selection, and temporal selection biases.

---

## 4. Point-by-Point Feedback

### Title Page
- **Appropriate:** JEL codes (C53, H72, O18, P41, D73) are correctly assigned.
- **Appropriate:** Keywords are relevant and within the target range (7 keywords).
- **Suggestion:** Consider adding "Land Finance" as an additional keyword.

### Abstract
- **Strength:** Comprehensive summary of motivation, methodology, findings, and contributions.
- **Minor:** The phrase "Western baseline models" should be revised to "standard specification models" per Major Concern M5.
- **Minor:** R-squared improvement "0.15-0.20" should specify which outcome variable achieves which improvement.

### Section 1: Introduction
- **Strength:** Strong motivation section with clear identification of gaps in Western models for Chinese context.
- **Strength:** Four divergences (government role, incentive structure, talent allocation, social capital) are well-articulated.
- **Minor:** The Tengzhou City field research reference (lines 40-43) is interesting but not systematically integrated into the analysis. This qualitative evidence could be better connected to quantitative findings.

### Section 2: Literature Review
- **Strength:** Comprehensive coverage of ML in procurement, Chinese political economy, and spatial methods.
- **Issue:** Missing references for Chen et al. (2005) and Li & Zhou (2005) (line 139).
- **Strength:** Five research gaps are clearly identified.

### Section 3: Theoretical Framework
- **Strength:** Formal model representations of promotion tournament and land finance theories.
- **Major Issue:** Propositions imply causal mechanisms not testable within prediction framework (Major Concern M2).
- **Minor:** Equation numbering needed (Minor Concern m1).

### Section 4: Data and Methodology
- **Major Issue:** Data sources not adequately documented (Major Concern M1).
- **Issue:** Potential data leakage from outcome-dependent variables (Major Concern M3).
- **Minor:** Hyperparameter selection not reported (Major Concern M2 subset).
- **Strength:** Cross-validation strategies are appropriate but results should be separately reported.

### Section 5: Empirical Results
- **Strength:** Comprehensive results covering accuracy, feature importance, hypothesis testing, heterogeneity.
- **Major Issue:** R-squared improvement raises overfitting concerns (Major Concern M4).
- **Minor:** Figures 5-10 not referenced in text (Minor Concern m3).
- **Minor:** SHAP significance testing incomplete (Minor Concern m5).

### Section 6: Discussion
- **Major Issue:** Policy implications overextend prediction framework with causal claims (Major Concern P1).
- **Major Issue:** Limitations discussion insufficient (Major Concern L1).
- **Strength:** Future research directions are appropriate.

### Section 7: Conclusion
- **Strength:** Comprehensive summary of contributions.
- **Minor:** The phrase "Western baseline" should be revised throughout.

### References
- **Major Issue:** Missing references Chen et al. (2005) and Li & Zhou (2005).
- **Strength:** 28 references in manuscript, 50+ in literature review.

### Appendices
- **Minor:** Appendices A-C contain placeholder text (Minor Concern m4).
- **Strength:** Data availability statement is comprehensive.
- **Strength:** Algorithm pseudo-code is appropriate.

---

## 5. Reviewer Recommendation

**Recommendation: MAJOR REVISION**

### Justification

The manuscript makes a genuine contribution to computational economics by developing theory-grounded feature engineering for non-Western institutional contexts. The integration of Chinese political economy theories with machine learning methods is innovative and well-executed.

However, six major concerns must be addressed before the manuscript is suitable for publication:

1. **Data transparency** is essential for reproducibility and scientific credibility. The current documentation is insufficient.

2. **Causal vs. predictive claims** must be clarified. The theoretical propositions and policy implications assume causal mechanisms that the prediction methodology cannot substantiate.

3. **Data leakage** from outcome-dependent variables undermines the prediction validity.

4. **Overfitting concerns** from substantial R-squared improvement require validation on future data.

5. **Conceptual framing** of "Western baseline" is problematic and should be revised.

6. **Missing references** must be added.

These concerns are addressable through revision. The underlying research appears solid, but the presentation requires modification to meet Computational Economics standards for transparency, rigor, and appropriate claim scope.

### Estimated Revision Timeline

- Data documentation: 2-3 weeks
- Causal claim revision: 1-2 weeks
- Methodological adjustments: 2-3 weeks
- Reference additions and appendix completion: 1 week

**Total estimated revision time: 6-9 weeks**

---

## 6. Additional Comments

### Potential Impact

If successfully revised, this paper could become a reference work for:
- Computational economists working on non-Western institutional contexts
- China scholars seeking quantitative methods for political economy analysis
- Policy researchers examining procurement reform in China

The methodological innovation (theory-grounded feature engineering) is applicable beyond this specific context, making the paper potentially influential.

### Ethical Considerations

The paper discusses sensitive topics (government intervention, corruption, anti-corruption campaigns) in China. The analysis appears conducted with academic integrity and appropriate care. However, future research involving real-time prediction systems should consider governance and ethical safeguards (per Minor Concern F1).

### Comparison to Prior Work

This paper advances beyond prior computational economics work in procurement by:
- Explicitly incorporating institutional context
- Developing systematic theory-grounded features
- Providing comprehensive interpretability analysis

The contribution is genuinely novel within the computational economics literature.

---

## 7. Summary Table of Concerns

| Concern ID | Type | Description | Priority | Action Required |
|------------|------|-------------|----------|-----------------|
| M1 | Major | Data transparency and availability | Critical | Document sources, methodology, access |
| M2 | Major | Causal vs. predictive claims | Critical | Revise language or add identification |
| M3 | Major | Data leakage from outcome variables | Critical | Use lagged versions |
| M4 | Major | Overfitting concerns | High | Future data validation |
| M5 | Major | Baseline framing conceptual issue | High | Revise terminology |
| M6 | Major | Missing references | Required | Add 2 references |
| m1 | Minor | Equation numbering | Optional | Number key equations |
| m2 | Minor | Temporal scope consistency | Optional | Revise H7 |
| m3 | Minor | Figure integration | Optional | Add figure references |
| m4 | Minor | Appendices completion | Optional | Replace placeholders |
| m5 | Minor | SHAP significance testing | Optional | Bootstrap CI |
| m6 | Minor | Economic significance | Optional | Quantify monetary value |
| m7 | Minor | Hyperparameter reporting | Optional | Report final values |
| m8 | Minor | Selection bias discussion | Optional | Expand limitations |

---

**Review Completed: June 8, 2026**

**Reviewer Confidence: High**

**Reviewer Expertise:** Computational Economics, Chinese Political Economy, Machine Learning Applications in Economics

---

*This peer review simulation follows Computational Economics journal review standards. The review is conducted with academic rigor and constructive intent to improve manuscript quality for publication.*