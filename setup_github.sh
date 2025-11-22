#!/bin/bash

# Script to push RAG project to GitHub
# Usage: ./setup_github.sh [repository-name]

REPO_NAME=${1:-"rag-ai-system"}
GITHUB_USER=$(git config user.name 2>/dev/null || echo "YOUR_GITHUB_USERNAME")

echo "🚀 Setting up GitHub repository: $REPO_NAME"
echo ""

# Check if remote already exists
if git remote get-url origin &>/dev/null; then
    echo "⚠️  Remote 'origin' already exists. Removing it..."
    git remote remove origin
fi

# Add GitHub remote
echo "📦 Adding GitHub remote..."
git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"

echo ""
echo "✅ Git remote configured!"
echo ""
echo "📝 Next steps:"
echo "   1. Go to https://github.com/new"
echo "   2. Create a new repository named: $REPO_NAME"
echo "   3. DO NOT initialize with README, .gitignore, or license"
echo "   4. Then run:"
echo ""
echo "      git push -u origin main"
echo ""
echo "   Or if your default branch is 'master':"
echo ""
echo "      git branch -M main"
echo "      git push -u origin main"
echo ""

