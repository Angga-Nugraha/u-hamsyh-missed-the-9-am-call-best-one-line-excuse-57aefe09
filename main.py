"""make.fun micro text entry: one-line excuse for missing the 9 AM call.

110 chars, single line, UTF-8 — inside the 1-120 char gate.
No imports; writes /output/entry.txt when available and always prints.
"""

ENTRY = "Sorry I missed the 9 AM call — my toddler hid my phone in the laundry basket and I found it on the spin cycle."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
