# GitHub 发布指南

## 准备工作

### 1. 创建GitHub账户
如果还没有GitHub账户，请先注册：https://github.com/signup

### 2. 安装Git（如果还没有）
```bash
# Windows: 下载并安装 https://git-scm.com/download/win
# 验证安装
git --version
```

### 3. 配置Git
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## 发布步骤

### 步骤1: 初始化Git仓库

```bash
cd C:\Users\LENOVO\papers\ce_county_bidding

# 初始化git仓库
git init

# 添加所有文件
git add .

# 创建首次提交
git commit -m "Initial commit: Government Intervention ML Framework

- Methodological framework for theory-grounded feature engineering
- Simulated data demonstration with full transparency
- Three manuscript versions for different journals
- Complete documentation and code
"
```

### 步骤2: 创建GitHub仓库

1. 登录 https://github.com
2. 点击右上角 "+" → "New repository"
3. 填写信息：
   - **Repository name**: `government-intervention-ml` 或 `ce_county_bidding`
   - **Description**: "Machine Learning Framework for Government Intervention Analysis - A Methodological Demonstration"
   - **Public** (推荐) 或 Private
   - **不要**勾选 "Add a README file" (我们已经有了)
   - **不要**勾选 "Add .gitignore" (我们已经有了)
   - **License**: MIT (我们已经有了)
4. 点击 "Create repository"

### 步骤3: 推送到GitHub

```bash
# 添加远程仓库（替换yourusername）
git remote add origin https://github.com/yourusername/government-intervention-ml.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 步骤4: 添加主题和描述

在GitHub仓库页面：
1. 点击 "About" 旁边的设置图标
2. 添加描述：`Machine Learning Framework for Government Intervention Analysis - Methodological Demonstration with Simulated Data`
3. 添加主题（Topics）：
   - `machine-learning`
   - `feature-engineering`
   - `government-intervention`
   - `chinese-political-economy`
   - `shap-interpretability`
   - `computational-social-science`
   - `methodological-framework`
   - `lightgbm`
4. 勾选 "Website"（如果有个人网站）

## 发布后设置

### 1. 创建Release

```bash
# 创建标签
git tag -a v1.0.0 -m "Version 1.0.0: Initial release

Features:
- Theory-grounded feature engineering framework
- Simulated data demonstration
- Three manuscript versions
- Complete documentation
- 10 visualization figures
"

# 推送标签
git push origin v1.0.0
```

在GitHub上：
1. 点击 "Releases" → "Draft a new release"
2. 选择标签 `v1.0.0`
3. 填写标题和说明
4. 上传 `manuscript_honest_with_images.docx` 作为附件
5. 点击 "Publish release"

### 2. 启用GitHub Pages（可选）

如果想要展示网页：
1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: main, / (root)
4. Save

### 3. 添加徽章

在README.md顶部添加：

```markdown
[![GitHub stars](https://img.shields.io/github/stars/yourusername/government-intervention-ml.svg)](https://github.com/yourusername/government-intervention-ml/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/yourusername/government-intervention-ml.svg)](https://github.com/yourusername/government-intervention-ml/issues)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/government-intervention-ml.svg)](https://github.com/yourusername/government-intervention-ml/network)
```

## 维护建议

### 定期更新

```bash
# 更新代码后
git add .
git commit -m "Update: description of changes"
git push origin main

# 创建新版本
git tag -a v1.1.0 -m "Version 1.1.0: Description"
git push origin v1.1.0
```

### 处理Issues

- 及时回复Issues
- 标记问题类型（bug, enhancement, documentation）
- 关闭已解决的问题

### 持续集成（可选）

创建 `.github/workflows/python-app.yml`:

```yaml
name: Python application

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.8
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    - name: Lint with flake8
      run: |
        pip install flake8
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
```

## 学术推广

### 1. 添加DOI（推荐）

使用Zenodo获取DOI：
1. 登录 https://zenodo.org
2. 链接GitHub账户
3. 启用此仓库
4. 每次Release会自动获得DOI

### 2. 学术社交网络

- **ResearchGate**: 上传论文和代码链接
- **Academia.edu**: 分享研究成果
- **LinkedIn**: 发布项目更新
- **Twitter**: 使用 #MachineLearning #ComputationalSocialScience

### 3. 论文中引用代码

在论文中添加：

```
The code and data for this study are publicly available at:
https://github.com/yourusername/government-intervention-ml
```

## 安全检查

发布前确认：

- [ ] 没有包含敏感信息（密码、API密钥等）
- [ ] .gitignore正确配置
- [ ] 没有包含过大的数据文件
- [ ] LICENSE文件存在
- [ ] README.md完整
- [ ] 所有敏感文件已排除

## 常见问题

### Q: 文件太大无法推送？
A: 使用Git LFS或移除大文件：
```bash
git lfs install
git lfs track "*.docx"
git lfs track "*.png"
```

### Q: 如何撤销错误提交？
A:
```bash
git reset --soft HEAD~1  # 撤销最后一次提交，保留更改
git reset --hard HEAD~1  # 撤销最后一次提交，丢弃更改
```

### Q: 如何更新README徽章？
A: 直接编辑README.md，push后会自动更新

---

**发布后记得**:
1. 在论文中引用GitHub链接
2. 定期维护和更新
3. 回复Issues和Pull Requests
4. 持续改进文档