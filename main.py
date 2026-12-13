"""The Coco Mademoiselle Copycat Perfume Recipe Contest — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = 'Mademoiselle-at-home (10 ml roller): 8.5 ml jojoba oil, then bergamot 6 drops, sweet orange 4, lychee fragrance oil 3, rose 5, jasmine 4, patchouli 3, vetiver 1, vanilla 2, white musk 3. Roll gently to mix; rest 7 days in a dark drawer, shaking daily. Patch-test first, and keep treated skin out of sun for 12 hours (bergamot can sensitize). It opens bright and citrusy, settles into clean rose-jasmine, and dries to soft patchouli-musk — an original inspired-by blend, not the commercial formula.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
