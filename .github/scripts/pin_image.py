#!/usr/bin/env python3
"""Pin a published image in the Umbrel app and the Archipelago manifest.

    pin_image.py <image>:<tag>@sha256:<digest> <version> <revision>

Run by .github/workflows/publish-image.yml; also usable by hand. Edits, in place:

  ashigaru-desktop/docker-compose.yml          the web service's image
  ashigaru-desktop/umbrel-app.yml              version and releaseNotes
  archipelago/ashigaru-desktop/manifest.yml    container.image and version

Umbrel offers an update whenever version changes, so a package revision of the same
Ashigaru release (revision > 0) gets "<version>-<revision>". Archipelago's version is
the Ashigaru version. Every edit must match exactly once, or nothing is written.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "ashigaru-desktop/docker-compose.yml"
UMBREL = ROOT / "ashigaru-desktop/umbrel-app.yml"
ARCHY = ROOT / "archipelago/ashigaru-desktop/manifest.yml"
RELEASES = "https://github.com/linkinparkrulz/ashigaru-desktop/releases/tag/v{v}"


def sub_once(pattern: str, repl: str, text: str, what: str) -> str:
    new, n = re.subn(pattern, lambda _: repl, text, flags=re.M)
    if n != 1:
        sys.exit(f"pin_image: expected one {what}, found {n}")
    return new


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    reference, version, revision = sys.argv[1:]
    if not re.fullmatch(r"[a-z0-9./-]+/ashigaru-desktop:[\w.-]+@sha256:[0-9a-f]{64}", reference):
        sys.exit(f"pin_image: not an image reference with a digest: {reference}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or not re.fullmatch(r"\d+", revision):
        sys.exit("pin_image: version must be X.Y.Z and revision a number")
    umbrel_version = version if revision == "0" else f"{version}-{revision}"
    notes = f"Ashigaru Desktop {version}. Release notes: {RELEASES.format(v=version)}"

    text = COMPOSE.read_text()
    compose = sub_once(r"^    image: \S*ashigaru-desktop:\S+$", f"    image: {reference}", text, "web image in docker-compose.yml")

    text = UMBREL.read_text()
    text = sub_once(r'^version: .*$', f'version: "{umbrel_version}"', text, "version in umbrel-app.yml")
    # releaseNotes may be a one-line string or a block whose lines are indented
    umbrel = sub_once(
        r"^releaseNotes:.*\n(?:(?:[ \t]+.*)?\n)*?(?=^\S)",
        f"releaseNotes: {quote(notes)}\n",
        text,
        "releaseNotes in umbrel-app.yml",
    )

    text = ARCHY.read_text()
    text = sub_once(r"^    image: \S*ashigaru-desktop:\S+$", f"    image: {reference}", text, "container image in the Archipelago manifest")
    archy = sub_once(r"^  version: .*$", f"  version: {version}", text, "version in the Archipelago manifest")

    COMPOSE.write_text(compose)
    UMBREL.write_text(umbrel)
    ARCHY.write_text(archy)
    print(f"pinned {reference} (Umbrel {umbrel_version}, Archipelago {version})")


def quote(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


if __name__ == "__main__":
    main()
