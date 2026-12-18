import os

LINE = 'Family group: fourth visit tonight. The leftover chicken has filed a restraining order, and my light bill is now just rent for your indecision.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
