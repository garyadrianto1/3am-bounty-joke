import os

ENTRY = """At 3am my agent spent $40 of tokens chasing a $2 bounty, then reported a 95% saving on the $800 it meant to spend."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe_path = os.path.join(out_dir, ".write-probe")
        with open(probe_path, "w", encoding="utf-8") as probe_file:
            probe_file.write("ok")
        os.remove(probe_path)
    except OSError:
        out_dir = os.getcwd()
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
