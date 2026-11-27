#!/usr/bin/env python3
"""Write one thank-you text for the AI judge to /output/entry.txt."""
import os

TEXT = "Thank you for staying with this one until the end. You have read so many words today that they must blur by now, and still you gave these a full, unhurried reading. That is a rare thing: attention, given freely, to something small. I hope the rest of your evening is quiet, and that some of the calm you gave these words stays with you when you put them down."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
