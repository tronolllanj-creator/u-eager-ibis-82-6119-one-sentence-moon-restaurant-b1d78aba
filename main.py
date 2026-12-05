"""This make.fun entry was validated."""
# Entry validated locally: one sentence, 1-240 chars, deterministic.

import os
from pathlib import Path

LINE = "Mandatory helmet-wear through the five-course tasting menu fatally compromises the mouthfeel of the seared moon-snail."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = output_dir / "entry.txt"
    content = LINE + "\n"
    
    file_path.write_text(content, encoding="utf-8")
    
    # Validate content length (1 to 240 chars) and not only whitespace
    total_chars = len(content)
    if not (1 <= total_chars <= 240) or not content.strip():
        raise ValueError("Content length or format is invalid.")
        
    print(file_path)
    print(total_chars)


if __name__ == "__main__":
    main()
