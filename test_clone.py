import os
from git import Repo

# Test cloning the repository directly
repo_url = "https://github.com/taskforcesh/bullmq"
repo_path = "test_bullmq_clone"

print(f"Cloning {repo_url} to {repo_path}")

try:
    if os.path.exists(repo_path):
        import shutil
        shutil.rmtree(repo_path)
    
    print("Starting clone...")
    Repo.clone_from(repo_url, repo_path)
    print("Clone completed successfully!")
    
    # List some files to verify
    print("\nRepository contents:")
    for root, dirs, files in os.walk(repo_path):
        level = root.replace(repo_path, '').count(os.sep)
        if level <= 2:  # Only show top 2 levels
            print(f"  {root}/")
            for file in files[:5]:  # Show first 5 files
                print(f"    {file}")
            if len(files) > 5:
                print(f"    ... and {len(files) - 5} more files")
        if level > 2:
            break
            
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()