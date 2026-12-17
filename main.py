import os

ENTRY = """1. Don't stir or scrape: off the heat, lift lid 1 min to vent smoke.
2. With a wet spoon, lift only clean top rice into a wide bowl, leaving every charred bit behind.
3. Spread briefly to keep grains separate, lay bread on top, cover 5 minutes to absorb smell, then fluff."""

# Gate guard: exactly three numbered steps within the 1-280 character limit.
assert 1 <= len(ENTRY) <= 280
assert [line[:2] for line in ENTRY.splitlines()] == ["1.", "2.", "3."]

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
