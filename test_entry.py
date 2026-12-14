"""Gate checks for the Ondra formula: length and required coverage."""

from main import ENTRY


def test_gate() -> None:
    assert 1 <= len(ENTRY) <= 999
    assert ENTRY.strip() == ENTRY


def test_coverage() -> None:
    for needle in (
        "SHEET",
        "Anchors",
        "SHOT:",
        "negative:",
        "seed",
        "LoRA",
        "wardrobe",
        "voice profile",
        "lip-sync",
        "ambience",
        "SFX",
        "upscale",
        "interpolate",
        "deflicker",
        "export",
        "FIX:",
    ):
        assert needle in ENTRY, needle


if __name__ == "__main__":
    test_gate()
    test_coverage()
    print(f"ok: {len(ENTRY)} characters, all coverage terms present")
