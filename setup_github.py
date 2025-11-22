#!/usr/bin/env python3
"""
Script to help set up GitHub repository for RAG project
"""
import subprocess
import sys
import os

def get_github_username():
    """Try to get GitHub username from git config"""
    try:
        result = subprocess.run(
            ['git', 'config', 'user.name'],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except:
        return None

def main():
    repo_name = sys.argv[1] if len(sys.argv) > 1 else "rag-ai-system"
    github_user = get_github_username()
    
    if not github_user:
        github_user = input("Enter your GitHub username: ").strip()
    
    print(f"\n🚀 Setting up GitHub repository: {repo_name}")
    print(f"📦 GitHub username: {github_user}\n")
    
    # Check if remote exists
    try:
        subprocess.run(['git', 'remote', 'get-url', 'origin'], 
                      capture_output=True, check=True)
        print("⚠️  Remote 'origin' already exists.")
        response = input("Remove existing remote? (y/n): ").strip().lower()
        if response == 'y':
            subprocess.run(['git', 'remote', 'remove', 'origin'], check=True)
            print("✅ Removed existing remote\n")
        else:
            print("❌ Keeping existing remote. Exiting.")
            return
    except subprocess.CalledProcessError:
        pass  # Remote doesn't exist, which is fine
    
    # Add remote
    remote_url = f"https://github.com/{github_user}/{repo_name}.git"
    subprocess.run(['git', 'remote', 'add', 'origin', remote_url], check=True)
    print(f"✅ Added remote: {remote_url}\n")
    
    # Check current branch
    try:
        result = subprocess.run(['git', 'branch', '--show-current'],
                              capture_output=True, text=True, check=True)
        current_branch = result.stdout.strip()
    except:
        current_branch = "main"
    
    if current_branch != "main":
        subprocess.run(['git', 'branch', '-M', 'main'], check=True)
        print("✅ Renamed branch to 'main'\n")
    
    print("=" * 60)
    print("📝 NEXT STEPS:")
    print("=" * 60)
    print(f"\n1. Create the repository on GitHub:")
    print(f"   👉 https://github.com/new")
    print(f"\n2. Repository details:")
    print(f"   - Name: {repo_name}")
    print(f"   - Description: RAG-based AI system for processing articles, videos, text, papers, and web links")
    print(f"   - Visibility: Public or Private (your choice)")
    print(f"   - ⚠️  DO NOT initialize with README, .gitignore, or license")
    print(f"\n3. After creating the repo, run:")
    print(f"   git push -u origin main")
    print(f"\n4. Your repo will be available at:")
    print(f"   https://github.com/{github_user}/{repo_name}")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

