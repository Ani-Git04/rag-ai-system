# GitHub Setup Instructions

## Option 1: Using GitHub Web Interface (Recommended)

1. **Create the repository on GitHub:**
   - Go to https://github.com/new
   - Repository name: `rag-ai-system` (or your preferred name)
   - Description: "RAG-based AI system for processing articles, videos, text, papers, and web links with summarization and Q&A"
   - Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)

2. **Push your code:**
   ```bash
   # Set your GitHub username (replace with your actual username)
   GITHUB_USER="your-github-username"
   REPO_NAME="rag-ai-system"
   
   # Add remote
   git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git
   
   # Push to GitHub
   git branch -M main
   git push -u origin main
   ```

## Option 2: Using the Setup Script

```bash
# Run the setup script
./setup_github.sh rag-ai-system

# Then follow the instructions it prints
```

## Option 3: Using GitHub CLI (if installed)

```bash
# Install GitHub CLI first: brew install gh
gh auth login
gh repo create rag-ai-system --public --source=. --remote=origin --push
```

## Suggested Repository Names

- `rag-ai-system` (default)
- `multi-source-rag`
- `intelligent-rag-system`
- `rag-document-qa`
- `universal-rag-platform`

## After Pushing

Your repository will be available at:
`https://github.com/YOUR_USERNAME/rag-ai-system`

## Adding a GitHub Token (Optional, for private repos)

If you're using a private repository or want to use HTTPS with a token:

1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate a new token with `repo` permissions
3. Use it when pushing:
   ```bash
   git remote set-url origin https://YOUR_TOKEN@github.com/USERNAME/rag-ai-system.git
   git push -u origin main
   ```

