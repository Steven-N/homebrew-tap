"""Render a formula only after checking every public release archive."""
import hashlib
import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

REPO = "Steven-N/c2blood"
TARGETS = ("macos-arm64", "linux-arm64", "linux-x86_64")
FORMULA = Path("Formula/c2blood.rb")
TEMPLATE = Path("scripts/c2blood.rb.in")


def render(version, sums, download):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable release")
    formula = TEMPLATE.read_text().replace("@VERSION@", version)
    for target in TARGETS:
        name = f"c2blood-{version}-{target}.tar.gz"
        hashes = re.findall(r"^([a-f0-9]{64})  " + re.escape(name) + "$", sums, re.M)
        if len(hashes) != 1 or hashlib.sha256(download(name)).hexdigest() != hashes[0]:
            raise ValueError(f"Missing, duplicate or incorrect checksum for {name}")
        formula = formula.replace("@" + target.upper().replace("-", "_") + "@", hashes[0])
    return formula


def main():
    try:
        with urlopen(f"https://api.github.com/repos/{REPO}/releases/latest", timeout=30) as f:
            release = json.load(f)
    except HTTPError as error:
        if error.code != 404 or FORMULA.exists():
            raise
        print("Waiting for the first public stable release.")
        return
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError(f"Unexpected release: {tag}")
    version = tag[1:]
    if FORMULA.exists():
        current = re.search(r'^  version "([^"]+)"', FORMULA.read_text(), re.M)[1]
        if tuple(map(int, version.split("."))) <= tuple(map(int, current.split("."))):
            print(f"Already at {current} or newer than {version}")
            return

    def download(name):
        with urlopen(f"https://github.com/{REPO}/releases/download/{tag}/{name}", timeout=90) as f:
            return f.read()

    result = render(version, download("SHA256SUMS").decode(), download)
    FORMULA.parent.mkdir(exist_ok=True)
    FORMULA.write_text(result)


if __name__ == "__main__":
    main()
