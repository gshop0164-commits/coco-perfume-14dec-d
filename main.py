import os

ENTRY = """Mademoiselle Balm — solid perfume in a tin (15 g)
You need: 15 g lip-balm tin, 5 g beeswax pellets, 9 ml jojoba oil, heatproof jug in a pan of hot water, oils below.
Base: 4 drops patchouli, 2 vetiver, 4 vanilla, 5 white musk.
Heart: 6 drops May rose (rose oil), 5 jasmine, 3 lychee fragrance oil.
Top: 7 drops Sicilian (sweet) orange, 6 bergamot.
1. Melt beeswax and jojoba in the jug over hot water, about 5 minutes; take off heat.
2. Stir in base, heart, then top oils — adding citrus last keeps it bright.
3. Pour into the tin; let it set 30 minutes at room temperature. Ready the same afternoon, no maceration.
4. Warm a fingertip on the balm, dab wrists and neck; patch-test first.
Handbag-friendly: body heat releases orange-bergamot, rose, jasmine and lychee over musk-vanilla-patchouli."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
