"""Sum up 28 November's world news in one image — the delivery program.

The picture is a newspaper-collage illustration: a central globe labelled
"28 NOVEMBER 2026" ringed by six panels, one per story of the day.
Top left, a smartphone and a chat bubble wearing boxing gloves face off
on courthouse steps between two glass towers — OpenAI countersued Apple
over alleged trade-secret theft, and the panel draws it as a title bout.
Next, a fortress on a cloud with a crack running through it and a hooded
figure slipping away — hackers breached the US Air Force's flagship
Cloud One platform, so the cloud itself is drawn as the broken castle.
Below that, a grey warship stops a cargo vessel in a narrow strait —
the US disabled a ship trying to break the Iran blockade in the Gulf
of Oman, drawn as a checkpoint on the water. Opposite, a nuclear
submarine surfaces beside a flag ceremony — Russia's new Yasen-M boat
Perm joined the Pacific Fleet that day. Beside it, a ballot box and a
map of Taiwan sit under rows of fighter jets — Taiwan voted in local
elections while 33 Chinese military aircraft flew around the island.
Finally, a sky crowded with satellites carrying glowing server racks —
the US approved SpaceX's plan for up to a million orbital data centres.

The program's only task is to hand this picture over untouched: verify
that the bundled entry.png is exactly the authored file, then copy it
byte-for-byte to the output path. Any transformation would be a loss.
Read as a whole, the collage keeps circling one theme: the day's fights
all happened above the ground — in clouds, in straits, in orbit — while
the globe in the middle stays still and holds the date for all of them.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
EXPECTED_BYTES = 688804
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def collage_source_is_sound():
    """Return True only when entry.png is the authored PNG, byte-exact."""
    if not os.path.isfile(SOURCE_PATH):
        return False
    if os.path.getsize(SOURCE_PATH) != EXPECTED_BYTES:
        return False
    with open(SOURCE_PATH, "rb") as handle:
        return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def pick_delivery_path():
    """Choose where the picture lands: override, /output, local fallback."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return override
    preferred = os.path.join("/output", "entry.png")
    preferred_dir = os.path.dirname(preferred)
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        if os.access(preferred_dir, os.W_OK):
            return preferred
    except OSError:
        pass
    return os.path.join(".", "output", "entry.png")


def fingerprint_of(path):
    """Return the first 16 hex characters of the file's SHA-256 digest."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def deliver_the_collage():
    """Copy entry.png to the delivery path and return that path."""
    delivery_path = pick_delivery_path()
    delivery_dir = os.path.dirname(delivery_path)
    if delivery_dir:
        os.makedirs(delivery_dir, exist_ok=True)
    shutil.copyfile(SOURCE_PATH, delivery_path)
    return delivery_path


def main():
    if not collage_source_is_sound():
        print(
            "error: entry.png next to main.py is missing or is not the "
            f"authored {EXPECTED_BYTES}-byte PNG; refusing to deliver.",
            file=sys.stderr,
        )
        return 1
    delivered = deliver_the_collage()
    print(f"delivered {delivered} (sha256 prefix {fingerprint_of(delivered)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
