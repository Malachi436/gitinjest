"""
Repository fetcher module.
Handles cloning GitHub repositories to local storage.
"""

import os
import shutil
from git import Repo, GitCommandError
from urllib.parse import urlparse


def fetch_repo(repo_url, base_clone_dir='repos'):
    """
    Clone a GitHub repository to local storage.
    
    Args:
        repo_url (str): The GitHub repository URL (e.g., https://github.com/user/repo.git)
        base_clone_dir (str): Base directory where repos will be cloned
        
    Returns:
        dict: Contains 'success' (bool), 'repo_path' (str), 'repo_name' (str), 
              'error' (str if failed)
              
    Example:
        result = fetch_repo("https://github.com/user/example-repo.git")
        if result['success']:
            print(f"Cloned to: {result['repo_path']}")
    """
    import time
    import random
    import tempfile
    import shutil
    from datetime import datetime
    
    try:
        # Parse the repository URL to extract the repo name
        parsed_url = urlparse(repo_url)
        repo_name = os.path.basename(parsed_url.path).replace('.git', '')
        
        if not repo_name:
            return {
                'success': False,
                'error': f"Could not parse repository name from URL: {repo_url}"
            }
        
        # Create base directory if it doesn't exist
        os.makedirs(base_clone_dir, exist_ok=True)
        
        # Define the local path where the repo will be cloned
        # Use timestamp to create unique directory names to avoid conflicts
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        repo_dir_name = f"{repo_name}_{timestamp}"
        repo_path = os.path.join(base_clone_dir, repo_dir_name)
        
        # Clone the repository
        print(f"📥 Cloning repository: {repo_url}")
        print(f"   Target path: {repo_path}")
        Repo.clone_from(repo_url, repo_path)
        print(f"✅ Successfully cloned '{repo_name}' to {repo_path}")
        
        return {
            'success': True,
            'repo_path': repo_path,
            'repo_name': repo_name,
            'repo_url': repo_url
        }
        
    except GitCommandError as e:
        # Git-specific errors (invalid URL, network issues, authentication)
        error_msg = f"Git error while cloning {repo_url}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg,
            'repo_url': repo_url
        }
        
    except PermissionError as e:
        # Permission issues (can't write to directory)
        error_msg = f"Permission denied while cloning {repo_url}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg,
            'repo_url': repo_url
        }
        
    except Exception as e:
        # Catch-all for unexpected errors
        error_msg = f"Unexpected error while cloning {repo_url}: {str(e)}"
        print(f"❌ {error_msg}")
        import traceback
        traceback.print_exc()
        return {
            'success': False,
            'error': error_msg,
            'repo_url': repo_url
        }


def get_repo_branch(repo_path):
    """
    Get the current branch of a cloned repository.
    
    Args:
        repo_path (str): Path to the cloned repository
        
    Returns:
        str: Branch name, or 'unknown' if unable to determine
    """
    try:
        repo = Repo(repo_path)
        return repo.active_branch.name
    except Exception as e:
        print(f"⚠️  Could not determine branch for {repo_path}: {e}")
        return 'unknown'
