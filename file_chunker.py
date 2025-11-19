"""
File chunking module.
Splits large files into smaller, manageable chunks for AI processing.
"""

import os
import re
from config import CHUNK_SIZE_LINES, MIN_CHUNK_SIZE


def detect_code_blocks(lines):
    """
    Detect logical code blocks (functions, classes) in the file.
    This is a simplified detector that works for Python, JavaScript, and similar languages.
    
    Args:
        lines (list): List of lines from the file
        
    Returns:
        list: List of tuples (start_line, end_line, block_type) for each detected block
    """
    blocks = []
    
    # Patterns for different block types
    # Python: def function_name, class ClassName
    # JavaScript: function name, class Name, const name = function
    # Java/C++: public/private void function, class Name
    
    patterns = {
        'function': re.compile(r'^\s*(def|function|func|fn|public|private|protected|static)?\s*\w+\s*\('),
        'class': re.compile(r'^\s*(class|interface|struct|enum)\s+\w+'),
        'method': re.compile(r'^\s*(public|private|protected|static|async)?\s*(static)?\s*\w+\s*\(')
    }
    
    in_block = False
    block_start = 0
    block_type = None
    indent_level = 0
    
    for i, line in enumerate(lines):
        stripped = line.lstrip()
        current_indent = len(line) - len(stripped)
        
        # Check if this line starts a new block
        for btype, pattern in patterns.items():
            if pattern.search(line):
                if in_block:
                    # Close previous block
                    blocks.append((block_start, i - 1, block_type))
                
                # Start new block
                in_block = True
                block_start = i
                block_type = btype
                indent_level = current_indent
                break
        
        # Check if we've exited the current block (dedent in Python-like languages)
        if in_block and stripped and not stripped.startswith('#') and not stripped.startswith('//'):
            if current_indent <= indent_level and i > block_start + 1:
                # End of block detected
                blocks.append((block_start, i - 1, block_type))
                in_block = False
    
    # Close any remaining open block
    if in_block:
        blocks.append((block_start, len(lines) - 1, block_type))
    
    return blocks


def chunk_by_lines(lines, chunk_size=CHUNK_SIZE_LINES):
    """
    Split file into chunks based on line count.
    Simple line-based chunking when logical block detection isn't suitable.
    
    Args:
        lines (list): List of lines from the file
        chunk_size (int): Target number of lines per chunk
        
    Returns:
        list: List of tuples (start_line, end_line)
    """
    chunks = []
    total_lines = len(lines)
    
    for start in range(0, total_lines, chunk_size):
        end = min(start + chunk_size - 1, total_lines - 1)
        chunks.append((start, end))
    
    return chunks


def chunk_file(file_path, chunk_size=CHUNK_SIZE_LINES, use_smart_chunking=True):
    """
    Read a file and split it into chunks.
    
    Supports two chunking strategies:
    1. Smart chunking: Attempts to split by logical code blocks (functions, classes)
    2. Simple chunking: Splits by fixed line count
    
    Args:
        file_path (str): Path to the file to chunk
        chunk_size (int): Target number of lines per chunk (for simple chunking)
        use_smart_chunking (bool): Try to detect and chunk by code blocks
        
    Returns:
        dict: Contains 'success' (bool), 'chunks' (list of chunk data),
              'error' (str if failed)
              
    Each chunk in 'chunks' is a dict with:
        - content (str): The actual text content of the chunk
        - start_line (int): Starting line number (1-indexed)
        - end_line (int): Ending line number (1-indexed)
        - chunk_type (str): 'block' or 'lines'
        - block_info (str, optional): Type of code block if applicable
        
    Example:
        result = chunk_file("/path/to/file.py")
        for chunk in result['chunks']:
            print(f"Lines {chunk['start_line']}-{chunk['end_line']}: "
                  f"{len(chunk['content'].split(chr(10)))} lines")
    """
    try:
        # Read the file
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            lines = content.split('\n')
        
        total_lines = len(lines)
        
        # Skip empty files or files with too few lines
        if total_lines < MIN_CHUNK_SIZE:
            return {
                'success': True,
                'chunks': [{
                    'content': content,
                    'start_line': 1,
                    'end_line': total_lines,
                    'chunk_type': 'whole_file',
                    'line_count': total_lines
                }]
            }
        
        chunks = []
        
        # Try smart chunking for code files
        if use_smart_chunking and file_path.endswith(('.py', '.js', '.jsx', '.ts', '.tsx', '.java', '.cpp', '.c', '.go')):
            blocks = detect_code_blocks(lines)
            
            # If we found meaningful blocks, use them
            if blocks:
                for start, end, block_type in blocks:
                    chunk_lines = lines[start:end + 1]
                    chunk_content = '\n'.join(chunk_lines)
                    
                    chunks.append({
                        'content': chunk_content,
                        'start_line': start + 1,  # Convert to 1-indexed
                        'end_line': end + 1,
                        'chunk_type': 'block',
                        'block_info': block_type,
                        'line_count': len(chunk_lines)
                    })
                
                print(f"   📦 Created {len(chunks)} block-based chunks from {file_path}")
                return {
                    'success': True,
                    'chunks': chunks
                }
        
        # Fall back to simple line-based chunking
        line_chunks = chunk_by_lines(lines, chunk_size)
        
        for start, end in line_chunks:
            chunk_lines = lines[start:end + 1]
            chunk_content = '\n'.join(chunk_lines)
            
            chunks.append({
                'content': chunk_content,
                'start_line': start + 1,  # Convert to 1-indexed
                'end_line': end + 1,
                'chunk_type': 'lines',
                'line_count': len(chunk_lines)
            })
        
        print(f"   📦 Created {len(chunks)} line-based chunks from {os.path.basename(file_path)}")
        
        return {
            'success': True,
            'chunks': chunks
        }
        
    except UnicodeDecodeError as e:
        error_msg = f"Encoding error reading {file_path}: {str(e)}"
        print(f"⚠️  {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
        
    except PermissionError as e:
        error_msg = f"Permission denied reading {file_path}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
        
    except Exception as e:
        error_msg = f"Unexpected error chunking {file_path}: {str(e)}"
        print(f"❌ {error_msg}")
        return {
            'success': False,
            'error': error_msg
        }
