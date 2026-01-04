# Frugal Expense Tracker - Contributing Guide

Thank you for your interest in contributing to Frugal Expense Tracker!

## Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Frugal Testing"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run tests**
   ```bash
   pytest tests/ -v
   ```

## Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and under 50 lines
- Write tests for new features

## Testing

- Write unit tests for new functions
- Ensure test coverage remains above 85%
- Run all tests before submitting PR
- Add integration tests for new workflows

## Pull Request Process

1. Create a feature branch
2. Make your changes
3. Add tests
4. Ensure all tests pass
5. Update documentation
6. Submit pull request

## Code Review

All contributions will be reviewed for:
- Code quality
- Test coverage
- Documentation
- Adherence to project standards

## Questions?

Open an issue for questions or discussions.
