"""One line, one excuse: why the game studio delayed its biggest game again."""
import os

LINE = "We delayed the game again because the final boss kept crashing - turns out it was the only one playtesting the game."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
