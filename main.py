import os

TEXT = """Kitchen Perfumery: inspired by Black Opium (not the brand formula)

Notes: top pear/pink pepper; heart jasmine/orange blossom; base coffee/vanilla/patchouli/cedar.
Small 30 g batch, by weight:
- Perfumer's alcohol (or 190-proof vodka): 24.0 g
- Vanilla extract/oil: 1.8 g
- Coffee absolute or strong coffee oil: 1.2 g
- Jasmine oil: 0.9 g
- Orange blossom (neroli) oil: 0.6 g
- Pear fragrance oil: 0.6 g
- Pink pepper oil: 0.3 g
- Patchouli oil: 0.3 g
- Cedarwood oil: 0.3 g

Method:
1. Weigh oils into a clean glass bottle; swirl 1 minute.
2. Add alcohol slowly, cap, shake gently 30 seconds.
3. Macerate in a cool dark cupboard 14 days, shaking once daily; rest 48 hours before use.
4. If cloudy, chill 24 hours and filter through a coffee filter into a spray bottle.

Safety: patch-test a drop on the inner elbow; wait 24 hours. Avoid eyes, broken skin, and flames; alcohol is flammable. Stop use if irritation occurs. Keep away from children and pets."""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
