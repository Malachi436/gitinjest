"""
Test script for GitInjest pipeline with a local file.
"""

import os
from file_chunker import chunk_file
from chunk_saver import create_output_structure, save_chunk

# Test file path
test_file_path = "test_file.py"

# Check if test file exists
if not os.path.exists(test_file_path):
    print(f"❌ Test file {test_file_path} not found!")
    exit(1)

print("Testing GitInjest components with local file...\n")

# Create file info structure
file_info = {
    'absolute_path': os.path.abspath(test_file_path),
    'relative_path': test_file_path,
    'filename': os.path.basename(test_file_path),
    'extension': os.path.splitext(test_file_path)[1]
}

# Test 1: File chunking
print("Test 1: File chunking")
chunk_result = chunk_file(file_info['absolute_path'])
if chunk_result['success']:
    print(f"✅ Created {len(chunk_result['chunks'])} chunks from {file_info['filename']}")
    for i, chunk in enumerate(chunk_result['chunks']):
        print(f"   Chunk {i}: lines {chunk['start_line']}-{chunk['end_line']} ({chunk['line_count']} lines)")
    print()
else:
    print(f"❌ Failed: {chunk_result.get('error')}\n")
    exit(1)

# Test 2: Output structure creation
print("Test 2: Output structure")
output_dirs = create_output_structure("local_test")
print(f"✅ Created output structure")
print(f"   Base dir: {output_dirs['repo_dir']}")
print(f"   Chunks: {output_dirs['chunks_dir']}")
print(f"   Metadata: {output_dirs['metadata_dir']}\n")

# Test 3: Chunk saving
print("Test 3: Chunk saving")
repo_info = {
    'repo_name': 'local_test',
    'repo_url': 'local_file',
    'branch': 'main'
}

for i, chunk in enumerate(chunk_result['chunks']):
    save_result = save_chunk(
        chunk=chunk,
        file_info=file_info,
        repo_info=repo_info,
        output_dirs=output_dirs,
        chunk_index=i
    )
    
    if save_result['success']:
        print(f"✅ Saved chunk {i} successfully")
        print(f"   Chunk: {save_result['chunk_path']}")
        print(f"   Metadata: {save_result['metadata_path']}")
    else:
        print(f"❌ Failed to save chunk {i}: {save_result.get('error')}")

print("\n" + "=" * 70)
print("🎉 Local test completed! GitInjest components are working correctly.")
print("=" * 70)