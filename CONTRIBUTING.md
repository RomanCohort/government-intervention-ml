# Contributing to Government Intervention ML Framework

Thank you for your interest in contributing! We welcome contributions that improve this methodological framework.

## Types of Contributions

### 1. Real Data Validation
If you have access to real government procurement data:
- Apply the framework to your data
- Report prediction accuracy comparisons
- Validate simulated patterns against empirical observations
- Share insights about feature performance

### 2. Feature Engineering Improvements
- Refine operationalization of theoretical concepts
- Propose new intervention-related features
- Improve feature specifications based on domain expertise
- Suggest alternative proxy measures

### 3. Methodological Enhancements
- Alternative ML algorithms (e.g., XGBoost, Neural Networks)
- Different validation strategies
- Enhanced interpretability methods
- Spatial econometrics integration

### 4. Cross-Cultural Adaptation
- Adapt framework to other institutional contexts
- Translate theoretical concepts to different settings
- Provide comparative analysis across countries

### 5. Documentation Improvements
- Clarify methodology explanations
- Add tutorials and examples
- Improve code comments
- Translate documentation to other languages

## Getting Started

### Development Setup

```bash
# Fork the repository
git clone https://github.com/yourusername/ce_county_bidding.git
cd ce_county_bidding

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
pip install pytest black flake8

# Create a branch for your contribution
git checkout -b feature/your-feature-name
```

### Code Standards

- **Python Style**: Follow PEP 8 guidelines
- **Documentation**: Include docstrings for all functions
- **Comments**: Explain complex logic, especially theoretical connections
- **Testing**: Add unit tests for new functionality
- **Transparency**: Clearly document any simulated data or assumptions

### Pull Request Process

1. **Create Issue**: Open an issue describing your proposed contribution
2. **Discuss**: Get feedback from maintainers before starting work
3. **Develop**: Make your changes in a feature branch
4. **Test**: Ensure all tests pass and add new tests if needed
5. **Document**: Update README, docstrings, and relevant documentation
6. **Submit**: Create a pull request with clear description

### Pull Request Checklist

- [ ] Code follows PEP 8 style guidelines
- [ ] All functions have docstrings
- [ ] Unit tests added for new functionality
- [ ] Documentation updated
- [ ] Simulated data clearly labeled (if applicable)
- [ ] No false claims about empirical evidence
- [ ] Theoretical attributions included

## Research Ethics

### Important Requirements

**Transparency**:
- Always disclose if using simulated data
- Explain simulation methodology
- Report limitations honestly

**Attribution**:
- Cite theoretical frameworks (Zhou Li'an, Zhou Feizhou, Oi, Walder)
- Credit data sources
- Acknowledge limitations

**Integrity**:
- Do not claim simulated results as empirical findings
- Do not overstate predictive power
- Acknowledge data limitations

## Code of Conduct

### Our Standards

- **Openness**: Welcome contributions from all backgrounds
- **Respect**: Treat all contributors with respect
- **Constructive**: Provide helpful, constructive feedback
- **Transparent**: Be honest about limitations and assumptions
- **Collaborative**: Work together to improve the framework

### Unacceptable Behavior

- Claiming simulated data as real
- Making false claims about empirical evidence
- Plagiarism or failing to attribute sources
- Discriminatory language or behavior
- Harassment or intimidation

## Questions?

- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Email**: [Your email] for collaboration inquiries
- **Documentation**: Check README.md and manuscript files

## Recognition

Contributors will be acknowledged in:
- README.md contributors section
- Release notes
- Academic publications (for significant contributions)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for helping improve this methodological framework!