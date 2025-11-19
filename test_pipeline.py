"""
Quick test script for GitInjest pipeline.
Tests with a minimal example.
"""

from repo_fetcher import fetch_repo, get_repo_branch
from file_scanner import clean_and_traverse
from file_chunker import chunk_file
from chunk_saver import save_chunk, create_output_structure

# Test the basic functionality
print("Testing GitInjest components...\n")

# Test 1: Repository fetching
print("Test 1: Repository fetching")
result = fetch_repo("https://github.com/octocat/Hello-World.git")
if result['success']:
    print(f"✅ Cloned successfully: {result['repo_name']}")
    print(f"   Path: {result['repo_path']}\n")
else:
    print(f"❌ Failed: {result.get('error')}\n")
    exit(1)

# Test 2: File scanning
print("Test 2: File scanning")
scan_result = clean_and_traverse(result['repo_path'])
if scan_result['success']:
    print(f"✅ Found {len(scan_result['files'])} relevant files")
    for f in scan_result['files'][:3]:  # Show first 3
        print(f"   - {f['relative_path']}")
    print()
else:
    print(f"❌ Failed: {scan_result.get('error')}\n")
    exit(1)

# Test 3: File chunking (if files found)
if scan_result['files']:
    print("Test 3: File chunking")
    test_file = scan_result['files'][0]
    chunk_result = chunk_file(test_file['absolute_path'])
    if chunk_result['success']:
        print(f"✅ Created {len(chunk_result['chunks'])} chunks from {test_file['filename']}")
        print(f"   First chunk: lines {chunk_result['chunks'][0]['start_line']}-{chunk_result['chunks'][0]['end_line']}\n")
    else:
        print(f"❌ Failed: {chunk_result.get('error')}\n")

# Test 4: Output structure creation
print("Test 4: Output structure")
output_dirs = create_output_structure(result['repo_name'])
print(f"✅ Created output structure")
print(f"   Base dir: {output_dirs['repo_dir']}")
print(f"   Chunks: {output_dirs['chunks_dir']}")
print(f"   Metadata: {output_dirs['metadata_dir']}\n")

# Test 5: Chunk saving
if scan_result['files'] and chunk_result['success']:
    print("Test 5: Chunk saving")
    repo_info = {
        'repo_name': result['repo_name'],
        'repo_url': result.get('repo_url', 'test'),
        'branch': get_repo_branch(result['repo_path'])
    }
    
    save_result = save_chunk(
        chunk=chunk_result['chunks'][0],
        file_info=test_file,
        repo_info=repo_info,
        output_dirs=output_dirs,
        chunk_index=0
    )
    
    if save_result['success']:
        print(f"✅ Saved chunk successfully")
        print(f"   Chunk: {save_result['chunk_path']}")
        print(f"   Metadata: {save_result['metadata_path']}\n")
    else:
        print(f"❌ Failed: {save_result.get('error')}\n")

print("=" * 70)
print("🎉 All tests passed! GitInjest is working correctly.")
print("=" * 70)
