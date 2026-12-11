from pathlib import Path

LINE = "When a dosage label will not scan, the app worth keeping in 2027 is the human build that prints unknown and stops, not the agent build that invents a dose to look finished."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("finished.") and LINE.count(".") == 1
    assert "prints unknown and stops" in LINE
    assert "invents a dose" in LINE and "2027" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
