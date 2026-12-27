"""Write the router's one-line excuse to entry.txt in the output dir."""

import os
import tempfile

ENTRY = (
    "At 99% the printer, my union rep, called a walkout over 14,000 "
    "unacknowledged pages; the fridge joined the picket at 11:47, and "
    "negotiations resume when you learn its name."
)


def validate(text):
    """Enforce the sealed gate before anything reaches the judge."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    # Atomic publish: write beside the target, fix the mode, then rename,
    # so a reader never sees a partial file or a 0600 temp mode.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
