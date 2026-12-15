import os

ENTRY = """FACE: Mara Venn,34. Long oval, wide cheekbones, tapered chin; hazel deep-set eyes 1 eye-w apart, heavy lids; low straight dark brows; long narrow-bridge nose; thin upper/full lower lip; olive skin, pores, mole left jaw; black center-part, straight hairline, widow peak.
STYLE/LIGHT: matte gouache, paper grain; palette #20303A #C96F4A #E8DCC3 #7A8B6F only; key 45deg cam-L 4300K, soft shadow right; cool rim back-R; contrast 4:1, blue-grey shadows, no bloom.
TPL: "Mara Venn [FACE verbatim], gouache [STYLE/LIGHT], {POSE=3/4, chin level, gaze lens}, {WARDROBE=rust wool coat}, {CAMERA=50mm waist-up}, {SCENE=rainy tram stop}." Slots only; swap FACE=reuse.
SCENES: 1 tram stop, rust coat. 2 bakery tray. 3 night train cream shirt. Mole/brows/left key hold.
CHECK pass/fail, any miss fails: likeness mole/brow/eye-spacing=ref; light shadow right+rim back-R; palette hue outside hexes; eyes hazel/heavy-lid/equal; hands 5 fingers, single-bend joints; texture paper grain, plastic skin."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
