# Contributing to Survey Insights

Thank you for your interest in contributing to Survey Insights!

These guidelines help team members collaborate effectively and maintain a clean, organized repository.

## 1. Getting Started

1. Clone the repository.
2. Navigate to the project directory.
3. Check the current branch.
4. Pull the latest changes before starting work.

```bash
git clone <repository-url>
cd survey-insights
git pull
```

## 2. Create a Feature Branch

Create a separate branch for each task instead of making changes directly to the main branch.

Example:

```bash
git switch -c feature/survey-data-cleaning
```

Use descriptive branch names such as:

- `feature/data-visualization`
- `feature/survey-analysis`
- `fix/missing-values`

## 3. Make and Commit Changes

Make the required changes and review them before committing.

```bash
git status
git add .
git commit -m "Add survey data cleaning process"
```

Use meaningful commit messages that explain what was changed.

## 4. Push Your Branch

Upload your feature branch to GitHub.

```bash
git push -u origin feature/survey-data-cleaning
```

## 5. Create a Pull Request

1. Open the repository on GitHub.
2. Select the Pull Requests section.
3. Click New Pull Request.
4. Select your feature branch as the source branch.
5. Select the target branch.
6. Add a descriptive title and summary.
7. Submit the Pull Request for review.

## 6. Code Review and Merging

- Review the proposed changes carefully.
- Check that files are stored in the correct folders.
- Verify that no sensitive data has been included.
- Address review comments.
- Merge the Pull Request after approval.

## 7. Best Practices

- Never commit passwords, API keys or `.env` files.
- Never upload confidential raw survey exports.
- Keep commits small and meaningful.
- Use separate branches for different tasks.
- Update documentation whenever project instructions change.
- Review changes before merging.

## 8. Reporting Issues

Use GitHub Issues to report bugs, suggest improvements or discuss project tasks.

Provide a clear title, detailed description and steps to reproduce a problem wherever applicable.

Thank you for contributing to Survey Insights!
