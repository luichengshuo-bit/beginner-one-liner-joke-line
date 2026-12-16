"""Write the One-Liner Laughs joke entry to /output/entry.txt."""

import os

ENTRY_TEXT = "My wife told me to stop acting like a flamingo, so I balanced the budget."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "entry.txt")
        # Test if we can write to /output
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        return
    except (OSError, PermissionError):
        pass
    
    # Fallback to local directory if /output is not writable
    fallback_path = "entry.txt"
    with open(fallback_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
