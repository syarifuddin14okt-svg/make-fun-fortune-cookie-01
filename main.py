#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers — one original line, at most 120 chars."""

LINE = "Every 'quick fix' is a future apology written in advance."

def verify_output():
    """Read the entry back as bytes and confirm it is exactly LINE."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match LINE"
    assert len(LINE) <= 120, "line exceeds the 120-character limit"
    return data

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()
    print(LINE)

if __name__ == "__main__":
    main()
