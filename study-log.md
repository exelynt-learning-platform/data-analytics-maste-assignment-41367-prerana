# GIT STUDY LOG

## 1. Commit History

The following is the output of git log --oneline:

3bf9e45 – Added study log and beginner mistakes.
457b11d (HEAD -> tracking-changes-study-notes-week1-21) Expand CSS notes with box model and flexbox
ee4b253 Expand HTML study notes with examples
9da57f0 (origin/tracking-changes-with-git-week1-21) Add initial HTML and CSS study notes
c1210b1 (origin/main, origin/HEAD, tracking-changes-study-notes-week1) Initial commit

## 2. Explanation of Each Commit

### Original Commit: Initial commit

Created the initial repository with the README.md file.

### Commit 1: Add initial HTML and CSS study notes

Created two files:
- html-notes.md
- css-notes.md

Added the initial study material covering HTML basics
and CSS fundamentals.

### Commit 2: Expand HTML notes with examples

Updated html-notes.md by adding HTML forms,
form elements and semantic HTML tags and some examples.

### Commit 3: Expand CSS notes with box model and flexbox

Updated css-notes.md by adding the CSS box model,
positioning and Flexbox properties.

### Commit 4: Add Git commit history and beginner mistakes.
Created study-log.md to document the Git commit history,
explain each commit, and describe two common beginner
mistakes and how to avoid them.  

## 3. Common Beginner Mistakes in Git

### Mistake 1: Committing sensitive information

Beginners sometimes accidentally commit passwords,
API keys, database credentials or other confidential data.

How to avoid:
- Never store passwords or API keys in public repositories.
- Use environment variables for sensitive information.
- Use a .gitignore file to exclude sensitive local files.
- Review staged changes before committing.

### Mistake 2: Creating huge mixed commits

Beginners sometimes combine unrelated changes into
one large commit, making the project history difficult
to understand.

How to avoid:
- Make small and focused commits.
- Group related changes together.
- Write clear and meaningful commit messages.
- Review changes using git status before committing.

