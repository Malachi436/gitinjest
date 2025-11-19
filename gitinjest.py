"""
GitInjest - A beginner-friendly pipeline for ingesting GitHub repositories for AI research.

This is the main entry point that orchestrates the entire pipeline:
1. Clone GitHub repositories
2. Scan for relevant files
3. Chunk files into manageable pieces
4. Save chunks with metadata

Author: AI Assistant
Version: 1.0.0
"""

import sys
from repo_fetcher import fetch_repo, get_repo_branch
from file_scanner import clean_and_traverse
from file_chunker import chunk_file
from chunk_saver import save_chunk, create_output_structure, save_summary


def process_repository(repo_url):
    """
    Process a single GitHub repository through the entire pipeline.
    
    This is the main orchestration function that:
    1. Clones the repository
    2. Scans for relevant files
    3. Chunks each file
    4. Saves chunks with metadata
    
    Args:
        repo_url (str): GitHub repository URL
        
    Returns:
        dict: Processing results with statistics
    """
    print(f"\n{'='*70}")
    print(f"🚀 Processing repository: {repo_url}")
    print(f"{'='*70}\n")
    
    # Statistics tracking
    stats = {
        'total_files': 0,
        'total_chunks': 0,
        'successful_chunks': 0,
        'failed_chunks': 0,
        'errors': []
    }
    
    # Step 1: Clone the repository
    print("Step 1: Cloning repository...")
    fetch_result = fetch_repo(repo_url)
    
    if not fetch_result['success']:
        stats['errors'].append(f"Clone failed: {fetch_result.get('error', 'Unknown error')}")
        return stats
    
    repo_path = fetch_result['repo_path']
    repo_name = fetch_result['repo_name']
    
    # Get the branch name
    branch = get_repo_branch(repo_path)
    
    # Step 2: Scan for relevant files
    print("\nStep 2: Scanning for relevant files...")
    scan_result = clean_and_traverse(repo_path)
    
    if not scan_result['success']:
        stats['errors'].append(f"Scan failed: {scan_result.get('error', 'Unknown error')}")
        return stats
    
    relevant_files = scan_result['files']
    stats['total_files'] = len(relevant_files)
    
    if not relevant_files:
        print("⚠️  No relevant files found in repository.")
        return stats
    
    # Step 3: Create output structure
    print("\nStep 3: Creating output directory structure...")
    output_dirs = create_output_structure(repo_name)
    print(f"✅ Output directory: {output_dirs['repo_dir']}")
    
    # Repository info for metadata
    repo_info = {
        'repo_name': repo_name,
        'repo_url': repo_url,
        'branch': branch
    }
    
    # Step 4: Process each file
    print(f"\nStep 4: Processing {len(relevant_files)} files...")
    
    for file_idx, file_info in enumerate(relevant_files, 1):
        print(f"\n[{file_idx}/{len(relevant_files)}] Processing: {file_info['relative_path']}")
        
        # Chunk the file
        chunk_result = chunk_file(file_info['absolute_path'])
        
        if not chunk_result['success']:
            stats['failed_chunks'] += 1
            stats['errors'].append(f"Failed to chunk {file_info['relative_path']}: "
                                 f"{chunk_result.get('error', 'Unknown error')}")
            continue
        
        chunks = chunk_result['chunks']
        stats['total_chunks'] += len(chunks)
        
        # Save each chunk
        for chunk_idx, chunk in enumerate(chunks):
            save_result = save_chunk(
                chunk=chunk,
                file_info=file_info,
                repo_info=repo_info,
                output_dirs=output_dirs,
                chunk_index=chunk_idx
            )
            
            if save_result['success']:
                stats['successful_chunks'] += 1
            else:
                stats['failed_chunks'] += 1
                stats['errors'].append(f"Failed to save chunk {chunk_idx} of "
                                     f"{file_info['relative_path']}: "
                                     f"{save_result.get('error', 'Unknown error')}")
    
    # Step 5: Save summary
    print("\nStep 5: Saving processing summary...")
    processing_stats = {
        'total_files_processed': stats['total_files'],
        'total_chunks_created': stats['total_chunks'],
        'successful_chunks': stats['successful_chunks'],
        'failed_chunks': stats['failed_chunks'],
        'scan_stats': scan_result.get('stats', {})
    }
    
    save_summary(repo_info, processing_stats, output_dirs)
    
    # Final summary
    print(f"\n{'='*70}")
    print(f"✅ PROCESSING COMPLETE")
    print(f"{'='*70}")
    print(f"Repository: {repo_name}")
    print(f"Files processed: {stats['total_files']}")
    print(f"Chunks created: {stats['total_chunks']}")
    print(f"Successful: {stats['successful_chunks']}")
    print(f"Failed: {stats['failed_chunks']}")
    print(f"Output directory: {output_dirs['repo_dir']}")
    print(f"{'='*70}\n")
    
    return stats


def main():
    """
    Main entry point for the GitInjest pipeline.
    
    You can modify this function to:
    - Read repository URLs from a file
    - Accept command-line arguments
    - Add a configuration file
    - Integrate with a database
    """
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                         GitInjest                            ║
    ║           GitHub Repository Ingestion Pipeline              ║
    ║                      Version 1.0.0                           ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # Example repository URLs
    # You can modify this list or read from a file
    repo_urls = [
        # Add your repository URLs here
        # Example:
        "https://github.com/taskforcesh/bullmq",
    ]
    
    # Check if repository URLs are provided
    if not repo_urls:
        print("⚠️  No repository URLs provided!")
        print("\nTo use GitInjest, please add repository URLs to the 'repo_urls' list in gitinjest.py")
        print("\nExample:")
        print('    repo_urls = [')
        print('        "https://github.com/username/example-repo.git",')
        print('    ]')
        print("\nOr run with command-line arguments:")
        print('    python gitinjest.py https://github.com/username/repo.git')
        print()
        
        # Check for command-line arguments
        if len(sys.argv) > 1:
            repo_urls = sys.argv[1:]
            print(f"✅ Using {len(repo_urls)} repository URL(s) from command line\n")
        else:
            return
    
    # Clean URLs by removing query parameters
    cleaned_repo_urls = []
    for url in repo_urls:
        # Remove query parameters if present
        if '?' in url:
            clean_url = url.split('?')[0]
            print(f"🔧 Cleaning URL: {url} -> {clean_url}")
            cleaned_repo_urls.append(clean_url)
        else:
            cleaned_repo_urls.append(url)
    
    # Process each repository
    total_repos = len(cleaned_repo_urls)
    successful_repos = 0
    
    for idx, repo_url in enumerate(cleaned_repo_urls, 1):
        print(f"\n{'#'*70}")
        print(f"# Repository {idx} of {total_repos}")
        print(f"{'#'*70}")
        
        stats = process_repository(repo_url)
        
        if stats['successful_chunks'] > 0:
            successful_repos += 1
    
    # Overall summary
    print(f"\n{'='*70}")
    print(f"🎉 ALL REPOSITORIES PROCESSED")
    print(f"{'='*70}")
    print(f"Total repositories: {total_repos}")
    print(f"Successfully processed: {successful_repos}")
    print(f"Failed: {total_repos - successful_repos}")
    print(f"{'='*70}\n")
    
    print("💡 Next steps:")
    print("   1. Check the 'gitinjest_output' directory for results")
    print("   2. Review the summary.json files for each repository")
    print("   3. Use the chunks and metadata for your AI research")
    print("   4. Extend the pipeline with embeddings or vector database integration")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user. Exiting gracefully...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
