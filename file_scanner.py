"""
File scanner module.
Traverses repository directories and filters relevant files.
"""

import os
from pathlib import Path
import fnmatch
from config import ALLOWED_EXTENSIONS, IGNORE_PATTERNS, MAX_FILE_SIZE_MB


def should_ignore(path_name):
    """
    Check if a file or directory should be ignored based on IGNORE_PATTERNS.
    
    Args:
        path_name (str): Name of the file or directory
        
    Returns:
        bool: True if should be ignored, False otherwise
    """
    for pattern in IGNORE_PATTERNS:
        # Handle wildcard patterns (e.g., *.pyc)
        if '*' in pattern:
            if fnmatch.fnmatch(path_name, pattern):
                return True
        # Handle exact matches
        elif path_name == pattern or path_name.endswith(pattern):
            return True
    return False


def is_file_too_large(file_path, max_size_mb=MAX_FILE_SIZE_MB):
    """
    Check if a file exceeds the maximum allowed size.
    
    Args:
        file_path (str): Path to the file
        max_size_mb (int): Maximum file size in megabytes
        
    Returns:
        bool: True if file is too large, False otherwise
    """
    try:
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
        return file_size_mb > max_size_mb
    except OSError:
        return True  # Treat inaccessible files as too large


def clean_and_traverse(repo_path, allowed_extensions=None):
    """
    Traverse a repository and collect paths to relevant files.
    
    This function walks through the repository directory tree, filtering out:
    - Ignored directories (e.g., node_modules, .git)
    - Files with disallowed extensions
    - Files that are too large
    - Files matching ignore patterns
    
    Args:
        repo_path (str): Path to the cloned repository
        allowed_extensions (set, optional): Set of allowed file extensions.
                                           Defaults to config.ALLOWED_EXTENSIONS
        
    Returns:
        dict: Contains 'success' (bool), 'files' (list of dicts with file info),
              'stats' (dict with scanning statistics), 'error' (str if failed)
              
    Example:
        result = clean_and_traverse("/path/to/repo")
        for file_info in result['files']:
            print(f"Found: {file_info['path']}")
    """
    if allowed_extensions is None:
        allowed_extensions = ALLOWED_EXTENSIONS
    
    try:
        relevant_files = []
        stats = {
            'total_scanned': 0,
            'total_ignored': 0,
            'total_too_large': 0,
            'total_relevant': 0,
            'ignored_dirs': 0
        }
        
        # Validate that repo_path exists
        if not os.path.exists(repo_path):
            return {
                'success': False,
                'error': f"Repository path does not exist: {repo_path}"
            }
        
        print(f"🔍 Scanning repository: {repo_path}")
        
        # Walk through the directory tree
        for root, dirs, files in os.walk(repo_path):
            # Filter out ignored directories IN PLACE
            # This prevents os.walk from descending into them
            dirs[:] = [d for d in dirs if not should_ignore(d)]
            stats['ignored_dirs'] += len([d for d in os.listdir(root) 
                                         if os.path.isdir(os.path.join(root, d)) 
                                         and should_ignore(d)])
            
            # Process each file in the current directory
            for filename in files:
                stats['total_scanned'] += 1
                
                # Skip ignored files
                if should_ignore(filename):
                    stats['total_ignored'] += 1
                    continue
                
                # Check file extension
                file_ext = os.path.splitext(filename)[1].lower()
                if file_ext not in allowed_extensions:
                    stats['total_ignored'] += 1
                    continue
                
                # Build full file path
                file_path = os.path.join(root, filename)
                
                # Skip files that are too large
                if is_file_too_large(file_path):
                    print(f"⚠️  Skipping large file: {file_path}")
                    stats['total_too_large'] += 1
                    continue
                
                # Calculate relative path from repo root
                relative_path = os.path.relpath(file_path, repo_path)
                
                # Add file info to results
                relevant_files.append({
                    'absolute_path': file_path,
                    'relative_path': relative_path,
                    'filename': filename,
                    'extension': file_ext,
                    'size_bytes': os.path.getsize(file_path)
                })
                
                stats['total_relevant'] += 1
        
        print(f"✅ Scan complete: Found {stats['total_relevant']} relevant files")
        print(f"   Scanned: {stats['total_scanned']} files, "
              f"Ignored: {stats['total_ignored']}, "
              f"Too large: {stats['total_too_large']}, "
              f"Ignored dirs: {stats['ignored_dirs']}")
        
        return {
            'success': True,
            'files': relevant_files,
            'stats': stats
        }
        
    except PermissionError as e:
        error_msg = f"Permission denied while scanning {repo_path}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
        
    except Exception as e:
        error_msg = f"Unexpected error while scanning {repo_path}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
