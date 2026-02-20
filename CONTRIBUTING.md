# Contributing to Ball Trajectory Estimator

Thank you for your interest in contributing.

## How to Contribute

### Reporting Issues

- Open an issue describing the bug or feature request
- Include steps to reproduce for bugs
- Mention your Python version and OS if relevant

### Submitting Changes

1. **Fork** the repository and clone your fork
2. **Create a branch** for your work:
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```
3. **Make your changes** and test locally
4. **Commit** with clear messages:
   ```bash
   git add .
   git commit -m "feat: add description of your change"
   ```
5. **Push** to your fork and open a Pull Request

### Commit Message Style

- Use present tense: "add" not "added"
- Use imperative mood: "fix bug" not "fixes bug"
- Prefix with type when helpful: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`

### Code Style

- Follow PEP 8
- Keep functions focused and docstrings clear
- Add type hints where practical

### Testing

- Run the script manually to verify behavior
- Test edge cases (e.g., angle near 0°, strong headwind, zero mass)

### Pull Request Guidelines

- Keep PRs small and focused
- Describe what changed and why
- Ensure the script runs without errors for typical inputs

## Questions

Open an issue for questions or discussions.
