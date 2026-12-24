"""Kitchen perfumery: an inspired-by Santal 33 formula (under the 1000-char gate)."""
import os

FORMULA = """SANTAL-INSPIRED FORMULA (10 g concentrate)
TOP: bergamot FCF 0.40 g; cardamom oil 0.35 g.
HEART: orris butter 0.25 g; violet leaf absolute (10% in alcohol) 0.20 g; Hedione 1.00 g.
BASE: sandalwood oil 3.20 g; Iso E Super 1.80 g; Atlas cedarwood 0.90 g; cypriol 0.30 g; birch tar (1% in alcohol) 0.15 g; Ambroxan 0.60 g; ethylene brassylate 0.85 g. Total 10.00 g.
METHOD: Weigh base, heart, then top into an amber bottle (0.01 g scale, tare between additions). Warm in a water bath only until orris/musk melt, swirling; never boil. Macerate capped 14 days dark, shaking daily week one. Dilute to 18% with 45.6 g perfumer's alcohol, rest 48 h, chill 2 h, paper-filter. Cardamom-iris opens to creamy sandalwood, dry cedar, papyrus smoke, soft leather.
SAFETY: Check SDS/IFRA limits; birch tar/violet leaf are pre-diluted for a reason. Patch-test one spray on inner elbow, wait 24-48 h; stop if it itches/reddens. Keep from flame, eyes, children, broken skin."""

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
        fh.write(FORMULA + '\n')

if __name__ == '__main__':
    main()
