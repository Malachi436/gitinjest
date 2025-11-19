"""
Example usage of the GitInjest pipeline.
This demonstrates how to use the pipeline with real repositories.
"""

from gitinjest import process_repository

# Example 1: Process a simple Python repository
# This is a small example repository with Python files
print("Example: Processing a Python repository\n")

# You can use any public GitHub repository
# Here are some examples you can try:

# Small educational repositories (good for testing):
repos_to_try = [
    # A simple Flask app example
    # "https://github.com/pallets/flask.git",  # (This is large, commented out)
    
    # A small utility repository
    # "https://github.com/kennethreitz/requests.git",  # (This is large, commented out)
    
    # For testing, try a small personal repo or create your own
    # "https://github.com/yourusername/yourrepo.git",
]

print("=" * 70)
print("GitInjest Example Usage")
print("=" * 70)
print()
print("To run this example:")
print("1. Uncomment one of the repository URLs above, or add your own")
print("2. Run: python example_usage.py")
print()
print("Or use the main script:")
print("   python gitinjest.py https://github.com/username/repo.git")
print()
print("=" * 70)
print()

# If you add a repository URL above, uncomment these lines:
# for repo_url in repos_to_try:
#     stats = process_repository(repo_url)
#     print(f"\nProcessing stats for {repo_url}:")
#     print(f"  Total files: {stats['total_files']}")
#     print(f"  Total chunks: {stats['total_chunks']}")
#     print(f"  Successful: {stats['successful_chunks']}")
#     print()
