"""
Chunk storage module.
Saves file chunks with metadata to structured output directories.
"""

import os
import json
from datetime import datetime
from pathlib import Path
from config import OUTPUT_DIR, METADATA_FORMAT


def sanitize_path(path_str):
    """
    Sanitize a path string to be safe for use as a directory/file name.
    Replaces problematic characters with underscores.
    
    Args:
        path_str (str): Path string to sanitize
        
    Returns:
        str: Sanitized path string
    """
    # Replace path separators and other problematic characters
    sanitized = path_str.replace('\\', '_').replace('/', '_')
    sanitized = sanitized.replace(':', '_').replace('*', '_')
    sanitized = sanitized.replace('?', '_').replace('"', '_')
    sanitized = sanitized.replace('<', '_').replace('>', '_')
    sanitized = sanitized.replace('|', '_')
    return sanitized


def create_output_structure(repo_name, base_output_dir=OUTPUT_DIR):
    """
    Create the output directory structure for a repository.
    
    Structure:
        gitinjest_output/
            repo_name/
                chunks/      # Individual chunk files
                metadata/    # Metadata JSON files
                summary.json # Overall summary
    
    Args:
        repo_name (str): Name of the repository
        base_output_dir (str): Base output directory
        
    Returns:
        dict: Paths to created directories
    """
    repo_output_dir = os.path.join(base_output_dir, sanitize_path(repo_name))
    chunks_dir = os.path.join(repo_output_dir, 'chunks')
    metadata_dir = os.path.join(repo_output_dir, 'metadata')
    
    # Create directories
    os.makedirs(chunks_dir, exist_ok=True)
    os.makedirs(metadata_dir, exist_ok=True)
    
    return {
        'repo_dir': repo_output_dir,
        'chunks_dir': chunks_dir,
        'metadata_dir': metadata_dir
    }


def save_chunk(chunk, file_info, repo_info, output_dirs, chunk_index=0):
    """
    Save a single chunk with its metadata to disk.
    
    This function saves:
    1. The chunk content as a text file
    2. Metadata about the chunk as a JSON file
    
    Args:
        chunk (dict): Chunk data from file_chunker.chunk_file()
                     Must contain: content, start_line, end_line, chunk_type
        file_info (dict): File metadata from file_scanner.clean_and_traverse()
                         Must contain: filename, relative_path, extension
        repo_info (dict): Repository metadata from repo_fetcher.fetch_repo()
                         Must contain: repo_name, repo_url
        output_dirs (dict): Output directory paths from create_output_structure()
        chunk_index (int): Index of this chunk (for multi-chunk files)
        
    Returns:
        dict: Contains 'success' (bool), 'chunk_path' (str), 'metadata_path' (str),
              'error' (str if failed)
              
    Example:
        result = save_chunk(chunk, file_info, repo_info, output_dirs, chunk_index=0)
        if result['success']:
            print(f"Saved to: {result['chunk_path']}")
    """
    try:
        # Create a unique identifier for this chunk
        # Format: filename_start-end_index.ext
        base_filename = os.path.splitext(file_info['filename'])[0]
        extension = file_info['extension']
        
        chunk_filename = f"{sanitize_path(base_filename)}_L{chunk['start_line']}-{chunk['end_line']}_C{chunk_index}{extension}"
        metadata_filename = f"{sanitize_path(base_filename)}_L{chunk['start_line']}-{chunk['end_line']}_C{chunk_index}.json"
        
        # Full paths
        chunk_path = os.path.join(output_dirs['chunks_dir'], chunk_filename)
        metadata_path = os.path.join(output_dirs['metadata_dir'], metadata_filename)
        
        # Save chunk content
        with open(chunk_path, 'w', encoding='utf-8', errors='ignore') as f:
            f.write(chunk['content'])
        
        # Prepare metadata
        metadata = {
            'chunk_info': {
                'chunk_index': chunk_index,
                'start_line': chunk['start_line'],
                'end_line': chunk['end_line'],
                'line_count': chunk['line_count'],
                'chunk_type': chunk['chunk_type'],
                'chunk_filename': chunk_filename
            },
            'file_info': {
                'original_filename': file_info['filename'],
                'relative_path': file_info['relative_path'],
                'extension': file_info['extension'],
                'size_bytes': file_info.get('size_bytes', 0)
            },
            'repo_info': {
                'repo_name': repo_info['repo_name'],
                'repo_url': repo_info.get('repo_url', 'unknown'),
                'branch': repo_info.get('branch', 'unknown')
            },
            'processing_info': {
                'created_at': datetime.now().isoformat(),
                'gitinjest_version': '1.0.0'
            }
        }
        
        # Add optional block info if available
        if 'block_info' in chunk:
            metadata['chunk_info']['block_info'] = chunk['block_info']
        
        # Save metadata
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        
        return {
            'success': True,
            'chunk_path': chunk_path,
            'metadata_path': metadata_path
        }
        
    except PermissionError as e:
        error_msg = f"Permission denied saving chunk: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
        
    except Exception as e:
        error_msg = f"Unexpected error saving chunk: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }


def save_summary(repo_info, processing_stats, output_dirs):
    """
    Save a summary JSON file for the entire repository processing.
    
    Args:
        repo_info (dict): Repository information
        processing_stats (dict): Statistics from processing
        output_dirs (dict): Output directory paths
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        summary_path = os.path.join(output_dirs['repo_dir'], 'summary.json')
        
        summary = {
            'repo_info': repo_info,
            'processing_stats': processing_stats,
            'output_structure': {
                'chunks_directory': output_dirs['chunks_dir'],
                'metadata_directory': output_dirs['metadata_dir']
            },
            'processed_at': datetime.now().isoformat()
        }
        
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2)
        
        print(f"📄 Summary saved to: {summary_path}")
        return True
        
    except Exception as e:
        print(f"⚠️  Could not save summary: {str(e)}")
        return False
