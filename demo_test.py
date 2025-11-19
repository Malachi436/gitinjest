"""
Demo test that creates a sample repo structure locally and tests the pipeline.
"""

import os
import shutil
from file_scanner import clean_and_traverse
from file_chunker import chunk_file
from chunk_saver import save_chunk, create_output_structure, save_summary

# Create a demo repository structure
demo_repo_path = "demo_repo"
if os.path.exists(demo_repo_path):
    shutil.rmtree(demo_repo_path, ignore_errors=True)

os.makedirs(demo_repo_path)

# Create some sample Python files
sample_code1 = """
def hello_world():
    '''A simple hello world function'''
    print("Hello, World!")
    return "Hello"

def add_numbers(a, b):
    '''Add two numbers together'''
    result = a + b
    return result

class Calculator:
    '''A simple calculator class'''
    
    def __init__(self):
        self.result = 0
    
    def add(self, x):
        self.result += x
        return self.result
    
    def subtract(self, x):
        self.result -= x
        return self.result
    
    def reset(self):
        self.result = 0
"""

sample_code2 = """
import json

def load_config(filename):
    '''Load configuration from JSON file'''
    with open(filename, 'r') as f:
        config = json.load(f)
    return config

def save_config(filename, config):
    '''Save configuration to JSON file'''
    with open(filename, 'w') as f:
        json.dump(config, f, indent=2)
"""

sample_readme = """
# Demo Repository

This is a sample repository for testing GitInjest.

## Features
- File scanning
- Code chunking
- Metadata generation

## Usage
Run the pipeline on this repo to see it in action!
"""

# Write files
with open(os.path.join(demo_repo_path, "main.py"), 'w') as f:
    f.write(sample_code1)

with open(os.path.join(demo_repo_path, "utils.py"), 'w') as f:
    f.write(sample_code2)

with open(os.path.join(demo_repo_path, "README.md"), 'w') as f:
    f.write(sample_readme)

# Create a subdirectory with more files
os.makedirs(os.path.join(demo_repo_path, "lib"))
with open(os.path.join(demo_repo_path, "lib", "helper.py"), 'w') as f:
    f.write("def helper_function():\n    pass\n")

print("=" * 70)
print("Demo Test: GitInjest Pipeline")
print("=" * 70)
print()

# Test the pipeline
print("Step 1: Scanning demo repository...")
scan_result = clean_and_traverse(demo_repo_path)

if scan_result['success']:
    print(f"✅ Found {len(scan_result['files'])} relevant files:")
    for f in scan_result['files']:
        print(f"   - {f['relative_path']} ({f['size_bytes']} bytes)")
    print()
else:
    print(f"❌ Scan failed: {scan_result.get('error')}")
    exit(1)

# Create output structure
print("Step 2: Creating output structure...")
output_dirs = create_output_structure("demo_repo")
print(f"✅ Output directory: {output_dirs['repo_dir']}")
print()

# Process each file
repo_info = {
    'repo_name': 'demo_repo',
    'repo_url': 'local_demo',
    'branch': 'main'
}

total_chunks = 0
print("Step 3: Processing files and creating chunks...")

for file_info in scan_result['files']:
    print(f"\nProcessing: {file_info['relative_path']}")
    
    # Chunk the file
    chunk_result = chunk_file(file_info['absolute_path'])
    
    if chunk_result['success']:
        chunks = chunk_result['chunks']
        print(f"   Created {len(chunks)} chunk(s)")
        
        # Save each chunk
        for idx, chunk in enumerate(chunks):
            save_result = save_chunk(
                chunk=chunk,
                file_info=file_info,
                repo_info=repo_info,
                output_dirs=output_dirs,
                chunk_index=idx
            )
            
            if save_result['success']:
                total_chunks += 1
                print(f"   ✅ Saved chunk {idx}: lines {chunk['start_line']}-{chunk['end_line']}")

print()
print("Step 4: Saving summary...")
processing_stats = {
    'total_files_processed': len(scan_result['files']),
    'total_chunks_created': total_chunks,
    'successful_chunks': total_chunks,
    'failed_chunks': 0,
    'scan_stats': scan_result['stats']
}
save_summary(repo_info, processing_stats, output_dirs)

print()
print("=" * 70)
print("✅ Demo Complete!")
print("=" * 70)
print(f"Files processed: {len(scan_result['files'])}")
print(f"Chunks created: {total_chunks}")
print(f"Output location: {output_dirs['repo_dir']}")
print()
print("Check the output directory to see:")
print("  - chunks/ folder with code chunks")
print("  - metadata/ folder with JSON metadata")
print("  - summary.json with overall statistics")
print("=" * 70)
