from pathlib import Path

ENTRY = (
    "You scratched my 8 button with your car key rather than touch brushed steel, "
    "so I'm holding the hoist brake at 7.5 until you press Help with a bare finger."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
