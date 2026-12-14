#!/usr/bin/env python3
import os

ENTRY = "My bed submitted a FOIA request and blacked out all the wake-up times"

def main():
    output_dir = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, 'entry.txt'), 'w') as f:
        f.write(ENTRY + '\n')

if __name__ == '__main__':
    main()
