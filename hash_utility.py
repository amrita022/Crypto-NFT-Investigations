#!/usr/bin/env python3
"""
SHA-256 Hash Utility for Evidence Integrity
OSINT Lab 9 - Crypto Investigations
"""

import hashlib
import os
from datetime import datetime

def compute_sha256(filepath):
    """Compute SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        return f"Error: {str(e)}"

def hash_directory(directory, output_file="hashes.txt"):
    """Generate hash manifest for all files in a directory."""
    manifest = []
    utc_time = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    
    manifest.append(f"Hash Manifest Generated: {utc_time}\n")
    manifest.append("=" * 80 + "\n\n")
    
    for root, dirs, files in os.walk(directory):
        for filename in files:
            if filename == output_file or filename.startswith('.'):
                continue
            
            filepath = os.path.join(root, filename)
            file_hash = compute_sha256(filepath)
            relative_path = os.path.relpath(filepath, directory)
            
            manifest.append(f"File: {relative_path}\n")
            manifest.append(f"SHA-256: {file_hash}\n")
            manifest.append(f"Size: {os.path.getsize(filepath)} bytes\n")
            manifest.append(f"Modified: {datetime.fromtimestamp(os.path.getmtime(filepath)).strftime('%Y-%m-%dT%H:%M:%SZ')}\n")
            manifest.append("-" * 80 + "\n")
    
    output_path = os.path.join(directory, output_file)
    with open(output_path, 'w') as f:
        f.writelines(manifest)
    
    print(f"Manifest saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python hash_utility.py <file_or_directory>")
        sys.exit(1)
    
    target = sys.argv[1]
    
    if os.path.isfile(target):
        print(f"SHA-256: {compute_sha256(target)}")
    elif os.path.isdir(target):
        hash_directory(target)
    else:
        print("Error: Path does not exist")