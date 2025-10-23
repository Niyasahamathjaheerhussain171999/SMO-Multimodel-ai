"""
Upload SMO Accuracy AI Model to GitHub Repository
Uploads all organized files to: https://github.com/Niyasahamathjaheerhussain171999/SMO-Multimodel-ai.git
"""

import os
import subprocess
import sys

def check_git_installed():
    """Check if git is installed"""
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def initialize_git_repo():
    """Initialize git repository and add remote"""
    print("=== UPLOADING TO GITHUB ===")
    print("=" * 40)
    
    # Check if git is installed
    if not check_git_installed():
        print("❌ Git is not installed!")
        print("Please install Git from: https://git-scm.com/downloads")
        return False
    
    try:
        # Initialize git repository
        print("Initializing git repository...")
        subprocess.run(["git", "init"], check=True)
        
        # Add remote origin
        print("Adding remote origin...")
        subprocess.run([
            "git", "remote", "add", "origin", 
            "https://github.com/Niyasahamathjaheerhussain171999/SMO-Multimodel-ai.git"
        ], check=True)
        
        # Add all files
        print("Adding all files...")
        subprocess.run(["git", "add", "."], check=True)
        
        # Create initial commit
        print("Creating initial commit...")
        subprocess.run([
            "git", "commit", "-m", 
            "Initial commit: SMO Accuracy AI Model - Professional Football Video Analysis System"
        ], check=True)
        
        # Set main branch
        print("Setting main branch...")
        subprocess.run(["git", "branch", "-M", "main"], check=True)
        
        # Push to GitHub
        print("Pushing to GitHub...")
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
        
        print("SUCCESS! Your SMO accuracy AI model has been uploaded to GitHub!")
        print("Repository: https://github.com/Niyasahamathjaheerhussain171999/SMO-Multimodel-ai.git")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"ERROR: {e}")
        print("TIP: Make sure you have GitHub access and the repository exists")
        return False

def create_gitignore():
    """Create .gitignore file"""
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Model files (large)
*.pt
*.pth
*.h5

# Video files (large)
*.mp4
*.avi
*.mov

# Temporary files
*.tmp
*.temp
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore_content)
    
    print("SUCCESS: Created .gitignore file")

def show_upload_summary():
    """Show what will be uploaded"""
    print("=== FILES TO UPLOAD ===")
    print("=" * 30)
    
    folders = ['core', 'results', 'runners', 'missions', 'models', 'docs']
    
    for folder in folders:
        if os.path.exists(folder):
            files = os.listdir(folder)
            print(f"FOLDER: {folder}/ ({len(files)} files)")
            for file in files[:3]:  # Show first 3 files
                print(f"   - {file}")
            if len(files) > 3:
                print(f"   ... and {len(files) - 3} more files")
        else:
            print(f"FOLDER: {folder}/ (empty)")
    
    # Show root files
    root_files = [f for f in os.listdir('.') if os.path.isfile(f) and not f.startswith('.')]
    print(f"ROOT FILES: ({len(root_files)} files)")
    for file in root_files[:5]:
        print(f"   - {file}")
    if len(root_files) > 5:
        print(f"   ... and {len(root_files) - 5} more files")

def main():
    """Main function"""
    print("=== SMO ACCURACY AI MODEL - GITHUB UPLOAD ===")
    print("=" * 50)
    print()
    
    print("Repository: https://github.com/Niyasahamathjaheerhussain171999/SMO-Multimodel-ai.git")
    print()
    
    # Show what will be uploaded
    show_upload_summary()
    print()
    
    # Create .gitignore
    create_gitignore()
    print()
    
    # Ask for confirmation
    response = input("Do you want to upload to GitHub? (y/n): ").strip().lower()
    
    if response == 'y' or response == 'yes':
        print("\nStarting upload...")
        success = initialize_git_repo()
        
        if success:
            print("\nUPLOAD COMPLETE!")
            print("Your SMO accuracy AI model is now on GitHub!")
            print("https://github.com/Niyasahamathjaheerhussain171999/SMO-Multimodel-ai.git")
        else:
            print("\nUpload failed. Please check the errors above.")
    else:
        print("Upload cancelled.")

if __name__ == "__main__":
    main()
