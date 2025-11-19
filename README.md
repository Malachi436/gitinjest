# GitInjest 🚀

A **beginner-friendly** Python pipeline for ingesting GitHub repositories for AI research. GitInjest clones repositories, filters relevant files, chunks them into manageable pieces, and saves them with rich metadata for downstream AI processing.

## ✨ Features

- 📥 **Clone GitHub repositories** automatically
- 🔍 **Smart file filtering** - only processes relevant files (.py, .js, .md, etc.)
- 🚫 **Intelligent ignoring** - skips unnecessary folders (node_modules, .git, etc.)
- 📦 **Smart chunking** - splits files by logical blocks (functions/classes) or line count
- 💾 **Structured output** - saves chunks with metadata in organized JSON format
- 🛡️ **Error handling** - gracefully handles clone failures, permission issues, etc.
- 🔧 **Highly modular** - easy to extend with embeddings, vector databases, etc.

## 📋 Requirements

- Python 3.7+
- Git installed on your system
- GitPython library

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download this repository
cd gitinjest

# Install dependencies
pip install -r requirements.txt
```

### 2. Basic Usage

**Option A: Edit the script directly**

Open `gitinjest.py` and add your repository URLs to the `repo_urls` list:

```python
repo_urls = [
    "https://github.com/username/repo1.git",
    "https://github.com/username/repo2.git",
]
```

Then run:

```bash
python gitinjest.py
```

**Option B: Command-line arguments**

```bash
python gitinjest.py https://github.com/username/repo.git
```

Or process multiple repositories:

```bash
python gitinjest.py https://github.com/user/repo1.git https://github.com/user/repo2.git
```

### 3. Check the Output

GitInjest creates a structured output directory:

```
gitinjest_output/
├── repo_name/
│   ├── chunks/              # Individual chunk files
│   │   ├── file_L1-75_C0.py
│   │   ├── file_L76-150_C1.py
│   │   └── ...
│   ├── metadata/            # Metadata JSON files
│   │   ├── file_L1-75_C0.json
│   │   ├── file_L76-150_C1.json
│   │   └── ...
│   └── summary.json         # Overall processing summary
```

## 📁 Project Structure

```
gitinjest/
├── gitinjest.py           # Main pipeline orchestrator
├── config.py              # Configuration (file extensions, ignore patterns)
├── repo_fetcher.py        # Repository cloning logic
├── file_scanner.py        # File traversal and filtering
├── file_chunker.py        # File chunking logic
├── chunk_saver.py         # Chunk storage with metadata
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🔧 Module Overview

### `gitinjest.py` - Main Pipeline
The orchestrator that ties everything together. Processes repositories through these steps:
1. Clone repository
2. Scan for relevant files
3. Chunk each file
4. Save chunks with metadata

### `config.py` - Configuration
Customize the pipeline behavior:
- **ALLOWED_EXTENSIONS**: File types to process (.py, .js, .md, etc.)
- **IGNORE_PATTERNS**: Folders/files to skip (node_modules, .git, etc.)
- **CHUNK_SIZE_LINES**: Target lines per chunk (default: 75)
- **OUTPUT_DIR**: Where to save results

### `repo_fetcher.py` - Repository Cloning
- `fetch_repo(url)`: Clone a GitHub repository
- `get_repo_branch(path)`: Get the active branch name

### `file_scanner.py` - File Discovery
- `clean_and_traverse(repo_path)`: Scan repository and filter relevant files
- `should_ignore(path)`: Check if file/folder should be ignored
- `is_file_too_large(path)`: Check file size limits

### `file_chunker.py` - File Chunking
- `chunk_file(path)`: Split file into chunks
- `detect_code_blocks(lines)`: Find functions/classes (smart chunking)
- `chunk_by_lines(lines)`: Simple line-based chunking

### `chunk_saver.py` - Storage
- `save_chunk(chunk, metadata)`: Save chunk with metadata
- `create_output_structure(repo)`: Set up output directories
- `save_summary(stats)`: Save processing summary

## 📊 Metadata Format

Each chunk is saved with rich metadata in JSON format:

```json
{
  "chunk_info": {
    "chunk_index": 0,
    "start_line": 1,
    "end_line": 75,
    "line_count": 75,
    "chunk_type": "block",
    "block_info": "function",
    "chunk_filename": "example_L1-75_C0.py"
  },
  "file_info": {
    "original_filename": "example.py",
    "relative_path": "src/example.py",
    "extension": ".py",
    "size_bytes": 4096
  },
  "repo_info": {
    "repo_name": "example-repo",
    "repo_url": "https://github.com/user/example-repo.git",
    "branch": "main"
  },
  "processing_info": {
    "created_at": "2025-11-12T10:30:00",
    "gitinjest_version": "1.0.0"
  }
}
```

## 🎨 Customization Examples

### Add More File Extensions

Edit `config.py`:

```python
ALLOWED_EXTENSIONS = {
    '.py', '.js', '.md',
    '.swift',  # Add Swift files
    '.kt',     # Add Kotlin files
}
```

### Change Chunk Size

Edit `config.py`:

```python
CHUNK_SIZE_LINES = 100  # Larger chunks
```

### Ignore Additional Patterns

Edit `config.py`:

```python
IGNORE_PATTERNS = {
    'node_modules',
    'test',        # Add: ignore test directories
    '*.config.js', # Add: ignore config files
}
```

### Process from a File List

Modify `gitinjest.py`:

```python
def main():
    # Read URLs from a text file
    with open('repos.txt', 'r') as f:
        repo_urls = [line.strip() for line in f if line.strip()]
    
    # ... rest of the code
```

## 🚀 Extension Ideas

This pipeline is designed to be extended! Here are some ideas:

### 1. Add Embeddings
```python
from openai import OpenAI

def create_embeddings(chunk_content):
    client = OpenAI()
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input=chunk_content
    )
    return response.data[0].embedding
```

### 2. Vector Database Integration
```python
import chromadb

def save_to_vectordb(chunk, metadata, embedding):
    client = chromadb.Client()
    collection = client.create_collection("code_chunks")
    collection.add(
        documents=[chunk],
        metadatas=[metadata],
        embeddings=[embedding]
    )
```

### 3. Semantic Search
```python
def search_chunks(query, collection):
    results = collection.query(
        query_texts=[query],
        n_results=10
    )
    return results
```

### 4. Code Analysis
```python
def analyze_code(chunk):
    # Add AST parsing, complexity analysis, etc.
    pass
```

## ⚠️ Troubleshooting

### Git Clone Errors
- **Authentication issues**: For private repos, set up SSH keys or use personal access tokens
- **Network issues**: Check your internet connection and firewall settings

### Permission Errors
- Run with appropriate permissions
- Check write access to output directory

### Large Repositories
- Adjust `MAX_FILE_SIZE_MB` in config.py
- Consider filtering specific file types only

### Encoding Errors
- The pipeline uses `errors='ignore'` to handle encoding issues
- Files are read with UTF-8 encoding by default

## 📝 Example Output

```
╔═══════════════════════════════════════════════════════════════╗
║                         GitInjest                            ║
║           GitHub Repository Ingestion Pipeline              ║
║                      Version 1.0.0                           ║
╚═══════════════════════════════════════════════════════════════╝

======================================================================
🚀 Processing repository: https://github.com/user/example-repo.git
======================================================================

Step 1: Cloning repository...
📥 Cloning repository: https://github.com/user/example-repo.git
✅ Successfully cloned 'example-repo' to repos\example-repo

Step 2: Scanning for relevant files...
🔍 Scanning repository: repos\example-repo
✅ Scan complete: Found 42 relevant files
   Scanned: 156 files, Ignored: 98, Too large: 0, Ignored dirs: 16

Step 3: Creating output directory structure...
✅ Output directory: gitinjest_output\example-repo

Step 4: Processing 42 files...

[1/42] Processing: src/main.py
   📦 Created 3 block-based chunks from src/main.py

...

Step 5: Saving processing summary...
📄 Summary saved to: gitinjest_output\example-repo\summary.json

======================================================================
✅ PROCESSING COMPLETE
======================================================================
Repository: example-repo
Files processed: 42
Chunks created: 127
Successful: 127
Failed: 0
Output directory: gitinjest_output\example-repo
======================================================================
```

## 🤝 Contributing

This is a beginner-friendly project! Feel free to:
- Add new features
- Improve documentation
- Report bugs
- Suggest enhancements

## 📄 License

This project is provided as-is for educational and research purposes.

## 🎯 Future Roadmap

- [ ] Web interface for repository input
- [ ] Database backend for chunk storage
- [ ] Automatic embedding generation
- [ ] Code quality metrics
- [ ] Duplicate detection
- [ ] Multi-language support improvements
- [ ] Progress bars for long operations
- [ ] Incremental updates (pull instead of re-clone)

## 💡 Tips

1. **Start small**: Test with a small repository first
2. **Customize config**: Adjust file types and chunk sizes for your use case
3. **Monitor output**: Check the summary.json for processing statistics
4. **Iterate**: The modular design makes it easy to add features incrementally

---

**Happy coding! 🎉**

For questions or issues, check the code comments - they're designed to be beginner-friendly!
