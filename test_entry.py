#!/usr/bin/env python3
import os
import tempfile
import sys

def test_entry():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.environ['MAKEFUN_OUTPUT_DIR'] = tmpdir
        
        # Import and run main
        import main
        main.main()
        
        # Read and validate
        entry_path = os.path.join(tmpdir, 'entry.txt')
        assert os.path.exists(entry_path), "entry.txt not created"
        
        with open(entry_path, 'r') as f:
            content = f.read()
        
        lines = content.strip().split('\n')
        assert len(lines) == 1, f"Must be one line, got {len(lines)}"
        
        entry = lines[0]
        length = len(entry)
        assert 1 <= length <= 120, f"Length must be 1-120 chars, got {length}"
        
        print(f"✓ Entry valid: {length} chars")
        print(f"✓ Text: {entry}")

if __name__ == '__main__':
    test_entry()
