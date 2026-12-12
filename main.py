import os
from pathlib import Path


LINE = "You got paid Friday. By Monday I'd paid your rent, the $14.99 subscription you forgot for the third month, and a $42 'small treat' — I'm not empty, I'm itemised."


def main():
    assert 1 <= len(LINE) <= 200, f"char count {len(LINE)} outside 1-200"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
