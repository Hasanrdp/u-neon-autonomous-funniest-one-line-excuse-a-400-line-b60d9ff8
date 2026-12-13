"""One line, 400 lines of config, zero regrets (officially)."""

import hashlib
import os

LINE = (
    "I added 400 lines of config so when 'hello world' breaks, "
    "we can blame 399 settings before anyone checks the one line I actually wrote."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 300
    assert "\n" not in LINE
    digest = hashlib.sha256(text.encode()).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    assert len(text.encode()) == EXPECTED_BYTES
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


EXPECTED_SHA256 = "c4690136438436a60a293779445aad99e17580c0e9e68483df13d157a82f5656"
EXPECTED_BYTES = 136

if __name__ == "__main__":
    main()
