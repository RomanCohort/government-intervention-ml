# 论文文档说明

## 生成的Word文档

### 1. manuscript_honest.docx (55KB)
- **纯文本版本**（无图片）
- 基于修改后的Markdown文件
- 明确说明使用模拟数据
- 诚实披露方法论

### 2. manuscript_honest_with_images.docx (3.7MB) ✅ **推荐使用**
- **完整版本**（包含所有图片）
- 基于TEX文件生成
- 包含9个研究图表
- 明确说明使用模拟数据
- 诚实披露方法论

## 主要修改内容

### 标题修改
- 原：Government Intervention Variables in County-Level Bidding Prediction
- 新：A Methodological Framework for Government Intervention in County-Level Bidding Prediction
- 标注：[Methodological Demonstration Using Simulated Data]

### 摘要修改
- 明确说明使用模拟数据
- 强调方法演示而非实证研究
- 移除误导性的数据声明

### 第4章重写
- 完全重写数据章节
- 详细说明模拟方法论
- 提供模拟代码示例
- 说明校准依据和来源

### 结论重写
- 强调方法论贡献
- 明确说明局限性
- 为未来研究提供模板

## 包含的图表

1. Figure 1 - Promotion Tournament Effects
2. Figure 2 - Land Finance Effects
3. Figure 3 - Institutional Constraints
4. Figure 4 - Temporal Heterogeneity
5. Figure 5 - Regional Heterogeneity
6. Figure 6 - Model Comparison
7. Figure 7 - SHAP Summary
8. Figure 8 - Partial Dependence
9. Figure 9 - Counterfactual Analysis

## 学术诚信声明

本文档已诚实披露：
- ✅ 数据是模拟的
- ✅ 方法论是演示性质的
- ✅ 结果不反映真实政府行为
- ✅ 提供了完整的模拟方法说明

## 文件位置

```
C:\Users\LENOVO\papers\ce_county_bidding\output\
├── manuscript_honest.docx              # 纯文本版本
├── manuscript_honest_with_images.docx  # 完整版本（推荐）
├── manuscript_final.md                 # 修改后的Markdown源文件
└── figures/                            # 图片文件夹
    ├── figure1_promotion_tournament.png
    ├── figure2_land_finance.png
    ├── ...
    └── figure10_shap_interaction.png
```

## 使用建议

### 如果是学术论文
使用 `manuscript_honest_with_images.docx`，这是最完整诚实的版本。

### 如果需要进一步修改
编辑 `manuscript_final.md` 文件，然后重新运行：
```bash
cd C:\Users\LENOVO\papers\ce_county_bidding\output
pandoc manuscript_final.md -o manuscript_new.docx
```

### 如果需要重新生成图片
```bash
python generate_figures.py
```

## 引用建议

如果引用本文，请明确说明：
- 本研究使用模拟数据
- 提供方法论框架
- 结果需要用真实数据验证

---

**生成时间**: 2026-06-09
**版本**: 2.0 (诚实版本)
**状态**: 已完成