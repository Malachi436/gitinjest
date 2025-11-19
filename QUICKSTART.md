# GitInjest Quick Start Guide 🚀

Get started with GitInjest in 5 minutes!

## 📦 Installation

```bash
# 1. Navigate to the gitinjest directory
cd gitinjest

# 2. Install dependencies (only GitPython required)
pip install -r requirements.txt
```

## 🎯 Quick Test

Run the demo to see GitInjest in action:

```bash
python demo_test.py
```

This will:
- Create a sample repository
- Scan and chunk files
- Generate output with metadata
- Show you the complete pipeline in action

## 🚀 Process a Real Repository

### Option 1: Command Line

```bash
python gitinjest.py https://github.com/username/repository.git
```

### Option 2: Edit the Script

1. Open `gitinjest.py`
2. Find the `repo_urls` list (around line 130)
3. Add your repository URLs:

```python
repo_urls = [
    "https://github.com/username/repo1.git",
    "https://github.com/username/repo2.git",
]
```

4. Run:

```bash
python gitinjest.py
```

## 📂 Output Structure

GitInjest creates organized output:

```
gitinjest_output/
└── repository_name/
    ├── chunks/          # Code chunks (50-100 lines each)
    ├── metadata/        # JSON metadata for each chunk
    └── summary.json     # Overall processing summary
```

## 🎨 Customize Settings

Edit `config.py` to customize:

- **File extensions**: Which file types to process
- **Ignore patterns**: What to skip (node_modules, .git, etc.)
- **Chunk size**: How many lines per chunk (default: 75)
- **Max file size**: Skip files larger than this

## 📊 Example Output

### Chunk File (`chunks/main_L1-75_C0.py`)
```python
def hello_world():
    print("Hello, World!")
# ... rest of code chunk ...
```

### Metadata File (`metadata/main_L1-75_C0.json`)
```json
{
  "chunk_info": {
    "start_line": 1,
    "end_line": 75,
    "chunk_type": "block"
  },
  "file_info": {
    "filename": "main.py",
    "relative_path": "src/main.py"
  },
  "repo_info": {
    "repo_name": "my-repo",
    "branch": "main"
  }
}
```

## 🔧 Common Use Cases

### 1. Process Multiple Repositories

```python
repos = [
    "https://github.com/user/repo1.git",
    "https://github.com/user/repo2.git",
]

for repo in repos:
    python gitinjest.py repo
```

### 2. Filter Specific File Types

Edit `config.py`:
```python
ALLOWED_EXTENSIONS = {
    '.py',  # Only Python files
}
```

### 3. Adjust Chunk Size

Edit `config.py`:
```python
CHUNK_SIZE_LINES = 100  # Larger chunks
```

## 🌟 Next Steps

1. **Run the demo**: `python demo_test.py`
2. **Test with a real repo**: Use a small public repository
3. **Check the output**: Explore `gitinjest_output/`
4. **Customize**: Edit `config.py` for your needs
5. **Extend**: Add embeddings, vector databases, etc.

## 📚 Need Help?

- Read the full [README.md](README.md)
- Check the inline comments in each module
- Run `python test_pipeline.py` for component testing

## 💡 Tips

- **Start small**: Test with a small repository first
- **Check output**: Review `summary.json` for statistics
- **Customize gradually**: Modify one setting at a time
- **Monitor errors**: Check console output for issues

---

**Ready to go!** Start with `python demo_test.py` to see it in action! 🎉
