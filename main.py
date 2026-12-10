import os

LINE = "Bitcoin closes tomorrow at $51,200 as the reclaim of $50,000 forces a short squeeze through thin weekend liquidity."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
