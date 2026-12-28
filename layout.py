"""Check an extracted system tree without modifying it."""
from argparse import ArgumentParser
from pathlib import Path

parser = ArgumentParser(description=__doc__)
parser.add_argument("system", type=Path)
root = parser.parse_args().system
if not root.is_dir():
    parser.error("Expected an extracted system directory")
groups = {
    "Play services": ("product/priv-app/GmsCore", "product/priv-app/PrebuiltGmsCore"),
    "Play Store": ("product/priv-app/Phonesky",),
    "Framework": ("system_ext/priv-app/GoogleServicesFramework",),
}
for label, folders in groups.items():
    found = any(p.is_file() for folder in folders for p in (root / folder).glob("*.apk"))
    print(label, "present" if found else "not found")
