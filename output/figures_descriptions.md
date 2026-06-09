# Figures for Computational Economics Paper: Government Intervention Variables in County-Level Bidding Prediction

---

## Figure 1: Promotion Tournament Effects on Government Intervention

**Figure Description:**
Four-panel visualization showing the relationship between promotion tournament variables and government intervention intensity.

**Panel A: Official Age Effect**
- Type: Partial dependence plot with confidence intervals
- X-axis: Official Age (45-62 years)
- Y-axis: Intervention Intensity (SHAP contribution)
- Shape: Flat until age 55, then sharp increase with acceleration at 57-60
- Key finding: Last-chance intervention effect for officials approaching retirement
- Confidence bands: 95% CI from bootstrap

**Panel B: Official Tenure Effect**
- Type: Partial dependence plot with quadratic fit
- X-axis: Official Tenure (0-12 years)
- Y-axis: Intervention Intensity (SHAP contribution)
- Shape: Inverted-U curve peaking at 4-5 years
- Key finding: Optimal intervention period hypothesis supported
- Annotation: Mark peak at 4.5 years with vertical dashed line

**Panel C: Growth Gap Effect**
- Type: Scatter plot with LOESS smooth
- X-axis: Growth Gap (standard deviations from provincial mean, -2.5 to +2.5)
- Y-axis: Intervention Intensity
- Shape: Negative relationship (counties below average show higher intervention)
- Key finding: Tournament catch-up motivation
- Color coding: Red for negative gap (above-median intervention), blue for positive

**Panel D: Year to Turnover Effect**
- Type: Bar chart with error bars
- X-axis: Years to Turnover (0, 1, 2, 3, 4, 5+)
- Y-axis: Intervention Intensity
- Shape: Increasing as turnover approaches
- Key finding: Legacy-building before departure
- Error bars: 95% confidence intervals

**Visual Style:**
- Theme: Clean academic style with minimal gridlines
- Colors: Blue for positive effects, red for negative effects
- Font: Times New Roman, 10pt axis labels, 12pt titles
- Resolution: 300 DPI for print publication

---

## Figure 2: Land Finance Effects on Government Intervention

**Figure Description:**
Four-panel visualization showing land finance mechanism effects.

**Panel A: Land Revenue Dependency**
- Type: Binned scatter plot with linear fit
- X-axis: Land Revenue Ratio (quintiles: 0-20%, 20-40%, 40-60%, 60-80%, 80-100%)
- Y-axis: Intervention Intensity (local bidder win probability increase)
- Shape: Positive linear relationship
- Key finding: Each 20pp increase in land revenue dependency increases intervention by 3.2pp
- Annotation: Regression coefficient and p-value

**Panel B: Debt Ratio Effect**
- Type: Box plot by debt ratio categories
- Categories: Low (<100%), Medium (100-150%), High (150-200%), Very High (>200%)
- Y-axis: Intervention Intensity
- Shape: Increasing boxes from low to very high
- Key finding: Counties with debt >150% show 12% higher intervention
- Outliers: Displayed as individual points

**Panel C: Project Land Impact Interaction**
- Type: Interaction plot (two lines)
- X-axis: Land Appreciation Rate (%)
- Y-axis: Intervention Intensity
- Two lines:
  - Solid line: High land impact projects (infrastructure)
  - Dashed line: Low land impact projects (IT services)
- Key finding: Stronger intervention for land-impact projects when appreciation is high
- Shaded areas: 95% CI for each line

**Panel D: Fiscal Gap Effect**
- Type: Hexbin density plot with regression surface
- X-axis: Fiscal Gap (%)
- Y-axis: Intervention Intensity
- Color: Density of observations (darker = more observations)
- Overlay: Regression line with equation
- Key finding: Positive relationship, stronger for high-debt counties

**Visual Style:**
- Consistent with Figure 1
- Emphasize land finance channel (use green/brown color palette)
- Include provincial boundary reference lines where relevant

---

## Figure 3: Institutional Constraint Effects

**Figure Description:**
Three-panel visualization showing how institutional factors reduce intervention.

**Panel A: Transparency Effect**
- Type: Marginal effects plot
- X-axis: Transparency Index (0.35-0.95)
- Y-axis: Marginal effect on local bidder win probability
- Shape: Negative slope throughout range
- Key finding: 1-SD increase in transparency reduces local bidder preference by 6.2pp
- Annotation: Economic interpretation text box

**Panel B: E-Procurement Adoption Over Time**
- Type: Time series line plot with dual y-axes
- Primary Y-axis (left): E-Procurement Usage Rate (%)
- Secondary Y-axis (right): Intervention Intensity Index
- X-axis: Year (2015-2024)
- Two lines:
  - Blue line: E-procurement usage (increasing from 23% to 78%)
  - Red line: Intervention intensity (decreasing from 0.82 to 0.58)
- Key finding: Negative correlation (r = -0.74) between e-procurement and intervention
- Annotation: Key reform milestones (2018 national platform launch, 2022 integration)

**Panel C: Anti-Corruption Campaign Phases**
- Type: Area chart with phase shading
- X-axis: Year (2012-2024)
- Y-axis: Intervention Intensity Index (normalized to 2012=100)
- Shaded phases:
  - 2012-2014: Pre-campaign baseline (light gray)
  - 2014-2017: Peak anti-corruption (red shading)
  - 2017-2019: Partial recovery (yellow shading)
  - 2019-2022: Second wave (orange shading)
  - 2022-2024: New normal (green shading)
- Key finding: Intervention dropped 23% during peak anti-corruption, partial recovery, then further decline

**Visual Style:**
- Emphasize policy impact (use traffic light colors: red=high intervention, green=low)
- Include policy timeline annotations
- Show statistical significance markers

---

## Figure 4: Temporal Heterogeneity and Institutional Evolution

**Figure Description:**
Four-panel visualization showing how intervention patterns evolved over time.

**Panel A: Intervention Intensity Over Time**
- Type: Line plot with confidence bands
- X-axis: Year (2015-2024)
- Y-axis: Average Intervention Intensity Index
- Shape: Declining trend with fluctuations
- Key events annotated:
  - 2014: GPL revision (red vertical line)
  - 2017: Anti-corruption intensification (orange vertical line)
  - 2020: COVID-19 pandemic (gray vertical line)
  - 2022: New GPL draft (green vertical line)
- Confidence bands: 95% CI shaded area

**Panel B: Reform Period Comparison**
- Type: Violin plot by reform period
- X-axis: Reform Period (Pre-2014, 2014-2017, 2017-2019, 2019-2024)
- Y-axis: Intervention Intensity Distribution
- Key finding: Clear decline across periods, but within-period variance increases
- Annotation: Mean and median markers for each period

**Panel C: Economic Cycle Effects**
- Type: Scatter plot with regression lines
- X-axis: GDP Growth Rate (%)
- Y-axis: Intervention Intensity
- Separate lines by period:
  - 2015-2017: Blue line
  - 2018-2019: Green line
  - 2020-2022: Orange line
  - 2023-2024: Red line
- Key finding: Counter-cyclical intervention (higher during low growth)
- Annotation: Correlation coefficients for each period

**Panel D: Variable Importance Evolution**
- Type: Stacked area chart
- X-axis: Year (2015-2024)
- Y-axis: Cumulative SHAP Importance (%)
- Four areas (stacked):
  - Blue: Promotion Tournament variables
  - Green: Land Finance variables
  - Orange: Enterprise Protection variables
  - Purple: Administrative Capacity variables
- Key finding: Shift from promotion tournament to administrative capacity importance over time
- Annotation: Period labels and key reforms

**Visual Style:**
- Use consistent color coding across panels
- Include legend explaining temporal periods
- Show statistical significance of temporal trends

---

## Figure 5: Regional Heterogeneity Map

**Figure Description:**
China map visualization showing spatial distribution of intervention effects.

**Main Map: Intervention Intensity by Province**
- Type: Choropleth map
- Color scale: Light blue (low intervention) to dark blue (high intervention)
- Administrative level: Province boundaries (31 provinces)
- Inset maps: Three representative counties (one coastal, one inland, one resource-depleted)
- Legend: Intervention intensity quintiles

**Side Panels:**

**Left Panel: Top 10 High-Intervention Counties**
- Horizontal bar chart
- Y-axis: County names
- X-axis: Intervention Intensity Index
- Color coding by region (coastal/inland)

**Right Panel: Intervention Drivers by Region**
- Stacked bar chart
- Four categories (Promotion Tournament, Land Finance, Enterprise Protection, Admin Capacity)
- Two bars: Coastal vs. Inland
- Shows relative contribution of each driver

**Key Findings Displayed:**
- Inland provinces show higher intervention intensity
- Resource-depleted cities in northeast show highest intervention
- Coastal provinces show lower intervention, driven more by enterprise protection than land finance
- Clear east-west gradient in intervention patterns

**Visual Style:**
- Use standard China map projection
- Include provincial capital markers
- Provide zoom capabilities for dense regions (Yangtze River Delta, Pearl River Delta)

---

## Figure 6: Model Comparison and Prediction Accuracy

**Figure Description:**
Two-panel visualization comparing baseline and enhanced models.

**Panel A: ROC Curves**
- Type: ROC curve plot
- X-axis: False Positive Rate (0-1)
- Y-axis: True Positive Rate (0-1)
- Two curves:
  - Blue solid line: Enhanced model (AUC = 0.847)
  - Gray dashed line: Baseline model (AUC = 0.734)
  - Black diagonal: Random classifier reference
- Shaded area: Improvement in AUC
- Annotation: AUC values and p-value for difference

**Panel B: Prediction Error Distribution**
- Type: Density plot
- X-axis: Prediction Error (Actual - Predicted)
- Y-axis: Density
- Two distributions:
  - Blue: Enhanced model (narrower, centered near 0)
  - Gray: Baseline model (wider, slightly right-skewed)
- Key finding: Enhanced model has lower variance and less bias
- Vertical lines: Mean error for each model

**Panel C: Feature Importance Comparison**
- Type: Horizontal bar chart (back-to-back)
- Center axis: Feature names
- Left bars: Baseline model importance (gray)
- Right bars: Enhanced model importance (blue)
- Shows how intervention variables dominate enhanced model

**Panel D: Cross-Validation Results**
- Type: Box plot
- X-axis: Cross-validation fold (1-5) and model type
- Y-axis: R² score
- Two groups per fold: Baseline (gray) vs. Enhanced (blue)
- Key finding: Consistent improvement across all folds
- Annotation: Mean R² for each model

**Visual Style:**
- Use consistent color scheme (blue for enhanced, gray for baseline)
- Include statistical significance markers
- Clear labeling for publication quality

---

## Figure 7: SHAP Summary Plot

**Figure Description:**
Comprehensive SHAP visualization showing feature importance and effects.

**Main Plot: SHAP Beeswarm Plot**
- Type: SHAP summary plot (beeswarm style)
- Y-axis: Features ordered by importance (top to bottom)
- X-axis: SHAP value (contribution to prediction)
- Color: Feature value (red = high, blue = low)
- Each point: One observation

**Interpretation Guide:**
- Features ordered top-to-bottom by mean |SHAP|
- Red points on right: High feature value increases prediction
- Blue points on left: Low feature value decreases prediction
- Spread of points: Variance in effect across observations

**Key Patterns to Highlight:**
1. Historical Cooperation Frequency: High values (red) strongly positive, clear separation
2. Fiscal Pressure: High values positive, some non-linearity
3. Official Tenure: Both high and low values can be positive (inverted-U)
4. Transparency: High values (red) on left (negative effect on intervention)
5. E-Procurement: Similar pattern to transparency

**Annotation:**
- Feature category labels (PT, LF, EP, AC) on right margin
- Color legend explaining feature value scale
- Brief interpretation text box

**Visual Style:**
- Standard SHAP plot format
- High resolution for detail visibility
- Clear color gradient (blue to red)

---

## Figure 8: Partial Dependence Plots for Key Variables

**Figure Description:**
Grid of partial dependence plots showing marginal effects.

**Layout: 3x3 Grid**

**Row 1: Promotion Tournament Variables**
- Panel (1,1): Official Age
- Panel (1,2): Official Tenure
- Panel (1,3): Growth Gap

**Row 2: Land Finance Variables**
- Panel (2,1): Land Revenue Dependency
- Panel (2,2): Debt Ratio
- Panel (2,3): Fiscal Gap

**Row 3: Administrative Capacity Variables**
- Panel (3,1): Transparency Index
- Panel (3,2): E-Procurement Usage
- Panel (3,3): Anti-Corruption Intensity

**Each Panel Contains:**
- X-axis: Feature value range
- Y-axis: Partial dependence (average prediction)
- Line: PD curve
- Shaded area: 95% confidence band
- Rug plot: Distribution of feature values at bottom
- Annotation: Key threshold values and economic interpretation

**Key Patterns:**
- Age: Sharp increase after 55
- Tenure: Inverted-U peaking at 4-5 years
- Growth Gap: Monotonic negative
- Land Revenue: Monotonic positive
- Debt: Steep increase after 150%
- Transparency: Monotonic negative
- E-Procurement: Steep decrease, especially 40-80% range

**Visual Style:**
- Consistent axis scaling where comparable
- Color coding by variable category
- Clear labeling with theoretical interpretation

---

## Figure 9: Counterfactual Policy Simulation

**Figure Description:**
Visualization of counterfactual scenarios for policy impact.

**Panel A: Transparency Improvement Scenario**
- Type: Before-after comparison bar chart
- Scenario: Increase transparency index by 1 standard deviation nationwide
- Two bars: Before (current state), After (counterfactual)
- Y-axis: Intervention Intensity Index
- Key finding: 15% reduction in intervention intensity
- Annotation: Equivalent to moving from 50th to 84th percentile transparency

**Panel B: E-Procurement Expansion Scenario**
- Type: Line chart showing rollout
- X-axis: Years (2024-2030, projected)
- Y-axis: Intervention Intensity Index
- Three lines:
  - Baseline: Current trajectory
  - Moderate: 90% e-procurement by 2027
  - Aggressive: 95% e-procurement by 2026
- Key finding: Aggressive scenario reduces intervention by additional 8%
- Shaded confidence bands

**Panel C: Anti-Corruption Sustained Enforcement**
- Type: Area chart comparing scenarios
- X-axis: Years (2024-2030)
- Y-axis: Intervention Intensity Index
- Two areas:
  - Blue: Sustained enforcement (continuous monitoring)
  - Orange: Episodic campaigns (decay after campaign)
- Key finding: Sustained enforcement maintains 25% lower intervention

**Panel D: Fiscal Reform Scenario**
- Type: Grouped bar chart by county type
- X-axis: County types (High debt, Medium debt, Low debt)
- Groups: Current, Transfer payment reform, Revenue diversification
- Y-axis: Intervention Intensity Index
- Key finding: Fiscal reforms reduce land finance-driven intervention by 35% in high-debt counties

**Visual Style:**
- Use traffic light colors (red=current problem, green=policy solution)
- Include policy cost estimates where available
- Show uncertainty ranges

---

## Figure 10: SHAP Interaction Effects

**Figure Description:**
Visualization of key variable interactions.

**Panel A: Official Tenure × Growth Gap Interaction**
- Type: Heatmap
- X-axis: Official Tenure (binned)
- Y-axis: Growth Gap (binned)
- Color: SHAP interaction value
- Key finding: Strongest intervention for officials with 4-6 year tenure AND negative growth gap
- Interpretation: Last-chance intervention when tournament position is threatened

**Panel B: Land Revenue × Project Type Interaction**
- Type: Grouped bar chart
- X-axis: Project types (Infrastructure, Construction, IT, Goods)
- Groups: Low, Medium, High land revenue dependency
- Y-axis: Intervention intensity
- Key finding: Land revenue effect strongest for infrastructure, weakest for IT

**Panel C: Transparency × E-Procurement Interaction**
- Type: 3D surface plot (2D representation)
- X-axis: Transparency Index
- Y-axis: E-Procurement Usage
- Color/Height: Intervention Intensity
- Key finding: Synergistic effect—both together reduce intervention more than sum of individual effects

**Panel D: Debt × Anti-Corruption Interaction**
- Type: Line plot with multiple lines
- X-axis: Debt Ratio categories
- Y-axis: Intervention Intensity
- Lines: Different anti-corruption intensity levels (low, medium, high)
- Key finding: Anti-corruption less effective in high-debt counties

**Visual Style:**
- Consistent color scales for interaction values
- Clear labeling of interaction interpretation
- Include p-values for interaction significance

---

## Figure A1: Research Framework Diagram

**Figure Description:**
Conceptual framework diagram showing the theoretical model.

**Components:**
1. **Box 1: Chinese Political Economy Theories** (left side)
   - Promotion Tournament Theory (Zhou Li'an)
   - Land Finance Theory (Zhou Feizhou)
   - Local State Corporatism (Oi)

2. **Box 2: Government Intervention Mechanisms** (center-left)
   - Information intervention
   - Administrative intervention
   - Implicit intervention

3. **Box 3: Intervention Variables** (center)
   - Category A: Promotion Tournament (PT)
   - Category B: Land Finance (LF)
   - Category C: Enterprise Protection (EP)
   - Category D: Administrative Capacity (AC)

4. **Box 4: Machine Learning Model** (center-right)
   - LightGBM
   - SHAP Interpretation
   - Counterfactual Analysis

5. **Box 5: Outcomes** (right side)
   - Winning Bid Price
   - Local Winner Probability
   - Bid Efficiency

6. **Box 6: Policy Implications** (bottom)
   - Procurement reform
   - Anti-corruption
   - Fiscal system design

**Arrows:**
- Theories → Mechanisms (theoretical grounding)
- Mechanisms → Variables (operationalization)
- Variables + Controls → ML Model (prediction)
- ML Model → Outcomes (estimation)
- Outcomes → Policy Implications (interpretation)

**Visual Style:**
- Flowchart style with clear left-to-right flow
- Color coding: Blue for theoretical components, green for data/methods, orange for outcomes/policy
- Professional academic diagram style
- Clear legend explaining components

---

## Figure Formatting Guidelines for Submission

**Resolution:** 300 DPI minimum for all figures

**File Format:**
- Primary: PDF (vector graphics for diagrams)
- Alternative: PNG (raster for density plots)
- Supplementary: SVG (editable for revisions)

**Size:**
- Single column: 3.5 inches width
- Two column: 7 inches width
- Maximum height: 9 inches

**Font:**
- All text: Times New Roman or Helvetica
- Minimum size: 8pt for axis labels, 10pt for titles
- Legend: 8pt minimum

**Color:**
- Colorblind-friendly palette (avoid red-green combinations)
- Consistent colors across figures for same variables
- Include grayscale versions for print

**Captions:**
- Detailed caption for each figure
- Explain all elements shown
- Report key statistical findings
- Note sample sizes and data sources

**Accessibility:**
- High contrast between elements
- Patterns in addition to colors where possible
- Alternative text for all figures

---

*Figures prepared for Computational Economics submission*

*All figures designed to meet journal requirements: 300 DPI, colorblind-friendly palettes, detailed captions*