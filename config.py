"""
Configuration file for GitInjest pipeline.
Contains file extensions, ignore patterns, and chunking settings.
"""

# File extensions to include (relevant files for AI research)
ALLOWED_EXTENSIONS = {
    '.py',   # Python files
    '.js',   # JavaScript files
    '.jsx',  # React JavaScript files
    '.ts',   # TypeScript files
    '.tsx',  # React TypeScript files
    '.md',   # Markdown documentation
    '.txt',  # Text files
    '.json', # JSON configuration files
    '.yaml', # YAML configuration files
    '.yml',  # YAML configuration files
    '.java', # Java files
    '.cpp',  # C++ files
    '.c',    # C files
    '.h',    # Header files
    '.go',   # Go files
    '.rs',   # Rust files
    '.rb',   # Ruby files
    '.php',  # PHP files
}

# Folders and files to ignore (common patterns)
IGNORE_PATTERNS = {
    # Dependency folders
    'node_modules',
    'venv',
    'env',
    '.venv',
    '__pycache__',
    'dist',
    'build',
    'target',
    '.gradle',
    'vendor',
    
    # Version control
    '.git',
    '.svn',
    '.hg',
    
    # IDE and editor folders
    '.idea',
    '.vscode',
    '.vs',
    
    # Log and cache folders
    'logs',
    'log',
    '.cache',
    'tmp',
    'temp',
    
    # OS-specific
    '.DS_Store',
    'Thumbs.db',
    
    # Build artifacts
    '*.pyc',
    '*.pyo',
    '*.class',
    '*.o',
    '*.so',
    '*.dll',
    '*.exe',
    '*.dylib',
    
    # Media files
    '*.png',
    '*.jpg',
    '*.jpeg',
    '*.gif',
    '*.svg',
    '*.ico',
    '*.mp4',
    '*.mp3',
    '*.wav',
    '*.pdf',
    
    # Environment and secrets
    '.env',
    '.env.local',
    '.env.production',
    'secrets.json',
    
    # Test coverage
    'coverage',
    '.coverage',
    '.nyc_output',
}

# Chunking configuration
CHUNK_SIZE_LINES = 75  # Target lines per chunk (50-100 range)
MIN_CHUNK_SIZE = 10    # Minimum lines to create a chunk
MAX_FILE_SIZE_MB = 10  # Skip files larger than this (in MB)

# Output configuration
OUTPUT_DIR = 'gitinjest_output'  # Base directory for output
METADATA_FORMAT = 'json'         # Format for metadata (json or text)
