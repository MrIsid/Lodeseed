"""Writes THIRD-PARTY-LICENSES.txt: the licenses of everything that goes into the program.

Run it after changing the dependencies: python3 tools/licenses.py
"""

import collections
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGETS = [
    "x86_64-pc-windows-msvc",
    "x86_64-unknown-linux-gnu",
    "x86_64-apple-darwin",
    "aarch64-apple-darwin",
]
LICENSE_FILE = re.compile(r"(licen[sc]e|copying|notice|unlicense)", re.I)
FONT_LICENSES = {"Hack-Regular.txt", "OFL.txt", "UFL.txt", "emoji-icon-font-mit-license.txt"}


def shipped_packages():
    """The crates linked into the program on any system, without those only used to build it."""
    found = {}
    for target in TARGETS:
        command = ["cargo", "metadata", "--locked", "--format-version", "1", "--filter-platform", target]
        data = json.loads(subprocess.run(command, cwd=ROOT, check=True, capture_output=True).stdout)
        packages = {p["id"]: p for p in data["packages"]}
        nodes = {n["id"]: n for n in data["resolve"]["nodes"]}
        root = data["resolve"]["root"]
        todo = [root]
        seen = set()
        while todo:
            here = todo.pop()
            if here in seen:
                continue
            seen.add(here)
            for dep in nodes[here]["deps"]:
                if any(kind["kind"] is None for kind in dep["dep_kinds"]):
                    todo.append(dep["pkg"])
        found.update({i: packages[i] for i in seen if i != root})
    return sorted(found.values(), key=lambda p: (p["name"], p["version"]))


def license_texts(package):
    folder = pathlib.Path(package["manifest_path"]).parent
    files = [f for f in sorted(folder.iterdir()) if f.is_file() and LICENSE_FILE.search(f.name)]
    for sub in ("LICENSES", "licenses", "license"):
        if (folder / sub).is_dir():
            files += [f for f in sorted((folder / sub).iterdir()) if f.is_file()]
    if (folder / "fonts").is_dir():
        files += [f for f in sorted((folder / "fonts").iterdir()) if f.name in FONT_LICENSES]
    return [clean(f.read_text(encoding="utf-8", errors="replace")) for f in files if f.suffix != ".rs"]


def clean(text):
    lines = [line.rstrip().expandtabs(4) for line in text.replace("\r\n", "\n").replace("\f", "").split("\n")]
    return "\n".join(lines).strip("\n")


def main():
    names = collections.OrderedDict()
    missing = []

    def add(name, text):
        names.setdefault(text, []).append(name)

    add("GoATS by AeroAstroid (the filters)", clean((ROOT / "LICENSE").read_text(encoding="utf-8")))
    cubiomes = ROOT / "submodules" / "cubiomes" / "LICENSE"
    add("Cubiomes by Cubitect (biomes, structures, map colours)", clean(cubiomes.read_text(encoding="utf-8")))

    packages = shipped_packages()
    for package in packages:
        texts = license_texts(package)
        if not texts:
            missing.append(package)
        for text in texts:
            add(f"{package['name']} {package['version']}", text)

    rule = "=" * 80
    out = ["Lodeseed contains work of the following projects.", ""]
    for text, users in names.items():
        out += [rule, *wrap(list(dict.fromkeys(users))), rule, "", text, ""]
    if missing:
        out += [rule, "Published without a license file; the license each one names:", rule, ""]
        for p in missing:
            authors = ", ".join(p["authors"]) or "its authors"
            out.append(f"{p['name']} {p['version']}: {p['license']}, by {authors}. {p['repository'] or ''}".rstrip())
        mit = (ROOT / "LICENSE").read_text(encoding="utf-8")
        out += ["", "The MIT license of those that name it:", "", clean(mit[mit.index("Permission is") :]), ""]
    (ROOT / "THIRD-PARTY-LICENSES.txt").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{len(packages)} crates, {len(names)} different texts, {len(missing)} without a file:", file=sys.stderr)
    for p in missing:
        print(" ", p["name"], p["license"], file=sys.stderr)


def wrap(users):
    lines, line = [], ""
    for user in users:
        if line and len(line) + len(user) > 76:
            lines.append(line + ",")
            line = ""
        line += (", " if line else "") + user
    return lines + [line]


if __name__ == "__main__":
    main()
