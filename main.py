# The houseplant files its annual review.
import os

# Revised: "watered" -> "remembered I exist" for the plant's voice.
LINE = ("Performance review: remembered I exist twice in March, apologised "
        "with a flood in April, and now introduces me to guests as 'the "
        "resilient one' — exceeds expectations, mostly by surviving him.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
