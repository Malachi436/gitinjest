# GitInjest Project Structure

## 📁 Core Pipeline Files

### `gitinjest.py` - Main Orchestrator
**Purpose**: Main entry point that coordinates the entire pipeline
**Key Functions**:
- `process_repository(repo_url)`: Processes a single repository through all steps
- `main()`: Entry point with command-line argument support

**Usage**:
```bash
python gitinjest.py https://github.com/username/repo.git
```

---

### `config.py` - Configuration
**Purpose**: Central configuration for all pipeline settings
**Key Settings**:
- `ALLOWED_EXTENSIONS`: File types to process (.py, .js, .md, etc.)
- `IGNORE_PATTERNS`: Files/folders to skip
- `CHUNK_SIZE_LINES`: Target chunk size (default: 75 lines)
- `OUTPUT_DIR`: Output directory name

**Customize**: Edit this file to change pipeline behavior

---

### `repo_fetcher.py` - Repository Cloning
**Purpose**: Clone GitHub repositories locally
**Key Functions**:
- `fetch_repo(url)`: Clone repository from URL
- `get_repo_branch(path)`: Get active branch name

**Features**:
- Error handling for network issues
- Permission error handling
- Automatic cleanup of existing repos

---

### `file_scanner.py` - File Discovery
**Purpose**: Traverse repositories and find relevant files
**Key Functions**:
- `clean_and_traverse(repo_path)`: Scan repository for relevant files
- `should_ignore(path)`: Check if file/folder should be ignored
- `is_file_too_large(path)`: Check file size limits

**Features**:
- Filters by file extension
- Skips ignored directories (node_modules, .git, etc.)
- Size limit checking

---

### `file_chunker.py` - File Chunking
**Purpose**: Split files into manageable chunks
**Key Functions**:
- `chunk_file(path)`: Main chunking function
- `detect_code_blocks(lines)`: Smart chunking by functions/classes
- `chunk_by_lines(lines)`: Simple line-based chunking

**Features**:
- Smart chunking: Detects functions, classes, methods
- Fallback to line-based chunking
- Configurable chunk size
- Supports multiple languages

---

### `chunk_saver.py` - Storage
**Purpose**: Save chunks with rich metadata
**Key Functions**:
- `save_chunk(chunk, metadata)`: Save chunk and metadata
- `create_output_structure(repo)`: Create directory structure
- `save_summary(stats)`: Save processing summary

**Output Structure**:
```
gitinjest_output/
└── repo_name/
    ├── chunks/
    ├── metadata/
    └── summary.json
```

---

## 🧪 Testing & Demo Files

### `demo_test.py` - Full Pipeline Demo
**Purpose**: Demonstrates the complete pipeline with sample data
**Usage**: `python demo_test.py`
**Creates**:
- Sample repository structure
- Processes files
- Generates output
- Shows all pipeline features

---

### `test_pipeline.py` - Component Testing
**Purpose**: Tests individual pipeline components
**Usage**: `python test_pipeline.py`
**Tests**:
- Repository cloning
- File scanning
- Chunking
- Saving

---

### `example_usage.py` - Usage Examples
**Purpose**: Shows how to use the pipeline programmatically
**Contains**: Example code and patterns

---

## 📚 Documentation Files

### `README.md` - Main Documentation
Comprehensive guide covering:
- Features and overview
- Installation instructions
- Usage examples
- Customization guide
- Extension ideas
- Troubleshooting

### `QUICKSTART.md` - Quick Start Guide
Get started in 5 minutes:
- Installation steps
- Quick test
- Basic usage
- Common use cases

### `PROJECT_STRUCTURE.md` - This File
Overview of all files and their purposes

---

## ⚙️ Configuration Files

### `requirements.txt` - Dependencies
**Single dependency**: GitPython==3.1.40
**Install**: `pip install -r requirements.txt`

### `.gitignore` - Git Ignore Rules
Excludes:
- Output directories
- Python cache files
- IDE files
- OS-specific files

---

## 📊 File Overview

| File | Lines | Purpose |
|------|-------|---------|
| `gitinjest.py` | ~240 | Main orchestrator |
| `repo_fetcher.py` | ~110 | Repository cloning |
| `file_scanner.py` | ~170 | File discovery |
| `file_chunker.py` | ~215 | File chunking |
| `chunk_saver.py` | ~200 | Chunk storage |
| `config.py` | ~105 | Configuration |
| `demo_test.py` | ~175 | Full demo |
| `test_pipeline.py` | ~85 | Component tests |

---

## 🔄 Data Flow

```
Input: GitHub URL
    ↓
[repo_fetcher] Clone repository
    ↓
[file_scanner] Find relevant files
    ↓
[file_chunker] Split into chunks
    ↓
[chunk_saver] Save with metadata
    ↓
Output: Chunks + Metadata + Summary
```

---

## 🎯 Module Dependencies

```
gitinjest.py
├── repo_fetcher.py
├── file_scanner.py
│   └── config.py
├── file_chunker.py
│   └── config.py
└── chunk_saver.py
    └── config.py
```

**External Dependencies**:
- GitPython (for git operations)
- Standard library modules (os, sys, json, re, etc.)

---

## 🚀 Extension Points

### 1. Add Embeddings
Modify `chunk_saver.py` to generate embeddings before saving

### 2. Database Integration
Replace file storage with database in `chunk_saver.py`

### 3. Custom Chunking
Add new chunking strategies to `file_chunker.py`

### 4. API Integration
Wrap `gitinjest.py` functions in a REST API

### 5. Batch Processing
Create a new script that reads repo URLs from a file/database

---

## 💡 Design Principles

1. **Modularity**: Each file has a single, clear purpose
2. **Error Handling**: Comprehensive error handling in all modules
3. **Beginner-Friendly**: Clear comments and documentation
4. **Extensibility**: Easy to add new features
5. **Testability**: Separate test files and demo scripts

---

## 📝 Code Style

- **Comments**: Every function has docstrings
- **Error Handling**: Try-except blocks with specific exceptions
- **Returns**: Consistent dict returns with 'success' key
- **Printing**: User-friendly console output with emojis
- **Naming**: Descriptive function and variable names

---

**Last Updated**: 2025-11-12
**Version**: 1.0.0
