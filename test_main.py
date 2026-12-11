from main import LINE


def test_gate():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.encode("utf-8")) == len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("finished.")
    assert LINE.count(".") == 1
    assert len(LINE.split()) >= 20
    assert "dosage label will not scan" in LINE
    assert "prints unknown and stops" in LINE
    assert "invents a dose" in LINE


if __name__ == "__main__":
    test_gate()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode())}")
