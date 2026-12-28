"""Check the Synorgy component catalog and prepare reviewable, pinned updates."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

DIRECT = ("inet", "bm25", "hnsw", "raft", "yamux")
MANIFESTS = ("pkg/psy_domain/package.blood", "pkg/psy_storage/package.blood")
DOCTOR = "pkg/psy_net/ecosystem.blood"
NOTICES = "THIRD_PARTY_NOTICES.md"
DB = "0xkernveil/BloodDB"
DB_PIN = "scripts/blooddb-linux.json"
WATCH = "docs/COMPONENTS.md"
CI = ".github/workflows/ci.yml"
BOOTSTRAP = "jkindrix/blood"
COMPILER = "anomalyco/blood"
SHA = r"[a-f0-9]{40}"
REPO = r"[\w.-]+/[\w.-]+"
HASH = r"blake3:[0-9a-f]{64}"
FILES = (*MANIFESTS, DOCTOR, NOTICES, "package.lock", "ECOSYSTEM.md", "README.md", DB_PIN, CI)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_files(root):
    return {path: (root / path).read_text(encoding="utf-8") for path in FILES}


def one(pattern, text):
    matches = re.findall(pattern, text)
    require(len(matches) == 1, f"Expected one match for {pattern}, got {len(matches)}")
    return matches[0]


def row(text, marker):
    return one(r"(?m)^.*" + re.escape(marker) + r".*$", text)


def repositories(files):
    return sorted(set(re.findall(r"https://github.com/(" + REPO + r")\)", files[NOTICES])) | {BOOTSTRAP})


def version(tag):
    require(re.fullmatch(r"v\d+\.\d+\.\d+", tag), f"Expected stable release, got {tag!r}")
    return tuple(map(int, tag[1:].split(".")))


def lock_entries(text):
    pins = {}
    for block in re.findall(r"    LockedDep \{\n([^{}]+)\n    \}", text):
        def field(key, pattern):
            return one(r'(?m)^      ' + key + r': "(' + pattern + r')"$', block)
        name = field("name", r"\w+")
        require(name not in pins, f"Duplicate dependency {name}")
        repo = field("url", r"https://github.com/" + REPO + r"\.git").removeprefix("https://github.com/").removesuffix(".git")
        pins[name] = dict(repo=repo, commit=field("commit", SHA), hash=field("hash", HASH),
                          version=field("version", r"\d+\.\d+\.\d+"))
    require(len(pins) == text.count("LockedDep") and set(pins) == set(DIRECT) | {"bitmap"},
            "Dependency graph changed. Review the new sources and permissions first.")
    return pins


def check(files):
    pins = lock_entries(files["package.lock"])
    for name, pin in pins.items():
        repo, sha = pin["repo"], pin["commit"]
        line = row(files[NOTICES], "| `"+name+"` |")
        require(all(x in line for x in [repo, sha, pin["hash"]]), f"Notice drift for {name}")
        require(sha[:8] in row(files["ECOSYSTEM.md"], f"github.com/{repo})"), f"Catalog drift for {name}")
        if name == "bitmap":
            continue
        license_id = line.split("|")[3].strip()
        require(license_id in ("MIT", "Apache-2.0"), f"Unapproved license for {repo}")
        pin["license"] = license_id
        manifest = row("\n".join(files[m] for m in MANIFESTS), f'name: "{name}"')
        require(f'rev: "{sha}"' in manifest and f'github.com/{repo}.git"' in manifest,
                f"Manifest drift for {name}")
        caps = line.split("|")[4].strip().strip("`")
        require(f'caps: {caps},' in manifest,
                f"Capability drift for {name}")
        require(f'"{name}":{{"rev":"{sha[:8]}"' in files[DOCTOR].replace('\\"', '"'),
                f"Doctor drift for {name}")
    db = json.loads(files[DB_PIN])
    version(db["tag"])
    require(re.fullmatch(SHA, db["commit"]) and re.fullmatch("[a-f0-9]{64}", db["sha256"]),
            "Invalid Linux BloodDB pin")
    for path in (NOTICES, "ECOSYSTEM.md", "README.md"):
        line = row(files[path], f"github.com/{DB})")
        require(db["tag"] in line and (path == "README.md" or
                db["commit"][:40 if path == NOTICES else 8] in line), f"BloodDB drift in {path}")
    return pins


def sync(files, changes, new_lock):
    """Allow only requested changes to revision, package version and content hash."""
    old = check(files)
    new = lock_entries(new_lock)
    require(set(changes) <= set(DIRECT), "Cannot move transitive dependencies independently")
    expected = files["package.lock"]
    for name, sha in changes.items():
        a, b = old[name], new[name]
        require(b["commit"] == sha, f"Resolver did not select {name} at {sha}")
        start = expected.index(f'name: "{name}"')
        end = expected.index("\n    }", start)
        block = expected[start:end]
        for field in ("commit", "version", "hash"):
            block = block.replace('"'+a[field]+'"', '"'+b[field]+'"')
        expected = expected[:start] + block + expected[end:]
    require(expected == new_lock, "Resolver changed sources, paths, permissions or other dependencies")
    files["package.lock"] = new_lock
    for name, sha in changes.items():
        a, b = old[name], new[name]
        for path in MANIFESTS:
            files[path] = files[path].replace(a["commit"], sha)
        for path in ("ECOSYSTEM.md", DOCTOR):
            files[path] = files[path].replace(a["commit"][:8], sha[:8])
        line = row(files[NOTICES], "| `"+name+"` |")
        updated = line.replace(a["commit"], sha).replace(a["hash"], b["hash"])
        updated = updated.replace("`v" + a["version"] + "`", "`v" + b["version"] + "`")
        files[NOTICES] = files[NOTICES].replace(line, updated)
    check(files)


def api(*args):
    data = subprocess.check_output(["gh", "api", *args], timeout=80)
    return json.loads(data)


def approve_source(info, license_id, old, new):
    repo = info["nameWithOwner"]
    require(not info["isArchived"] and (info["licenseInfo"] or {}).get("spdxId") == license_id,
            f"Review archive or license change for {repo}")
    require(re.fullmatch(SHA, new), f"Invalid revision for {repo}")
    if old != new:
        compare = api(f"repos/{repo}/compare/{old}...{new}?per_page=1")
        require(compare["status"] == "ahead", f"Non-forward revision for {repo}")


def upstreams(names):
    fields = """nameWithOwner isArchived licenseInfo{spdxId} defaultBranchRef{target{oid}}
                latestRelease{tagName tagCommit{oid} isPrerelease}"""
    query = "query {" + " ".join(
        f'r{i}:repository(owner:"{repo.split("/")[0]}",name:"{repo.split("/")[1]}"){{{fields}}}'
        for i, repo in enumerate(names)) + "}"
    result = api("graphql", "-f", "query=" + query)
    require(not result.get("errors"), "Incomplete upstream metadata")
    data = {}
    for i, repo in enumerate(names):
        info = result["data"][f"r{i}"]
        require(info and info["nameWithOwner"].lower() == repo.lower(), f"Missing or renamed project: {repo}")
        require(re.fullmatch(SHA, info["defaultBranchRef"]["target"]["oid"]), f"No HEAD for {repo}")
        release = info["latestRelease"]
        if release:
            require(not release["isPrerelease"] and re.fullmatch(r"[\w./+-]{1,100}", release["tagName"]),
                    f"Unexpected release tag for {repo}")
        data[repo] = info
    return data


def update_db(files, info):
    pin = json.loads(files[DB_PIN])
    release = info["latestRelease"]
    require(release and release["tagCommit"], "Missing stable BloodDB tag")
    tag, sha = release["tagName"], release["tagCommit"]["oid"]
    require(version(tag) >= version(pin["tag"]), "BloodDB release moved backwards")
    approve_source(info, "MIT", pin["commit"], sha)
    asset = f"blooddb-{tag}-linux-x86_64.tar.gz"
    assets = api(f"repos/{DB}/releases/tags/{tag}")["assets"]
    hashes = [a["digest"] for a in assets if a["name"] == asset]
    require(len(hashes) == 1 and re.fullmatch("sha256:[a-f0-9]{64}", hashes[0] or ""),
            "Missing SHA-256 on the BloodDB release")
    new_pin = dict(tag=tag, commit=sha, sha256=hashes[0][7:])
    if tag == pin["tag"]:
        require(pin == new_pin, "BloodDB tag or binary replaced. Manual review required.")
        return
    files[DB_PIN] = json.dumps(new_pin, indent=2) + "\n"
    for path in (NOTICES, "ECOSYSTEM.md", "README.md"):
        line = row(files[path], f"github.com/{DB})")
        new = line.replace(pin["tag"], tag).replace(pin["commit"], sha)
        files[path] = files[path].replace(line, new.replace(pin["commit"][:8], sha[:8]))


def resolve(files, changes):
    """Use the pinned resolver in a disposable workspace. Never synthesize a hash."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for src in [Path("workspace.blood"), Path("package.lock"), *Path("pkg").glob("*/package.blood"),
                    *Path("app").glob("*/package.blood")]:
            (root / src).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, root / src)
        pins = check(files)
        for path in MANIFESTS:
            text = files[path]
            for name, sha in changes.items():
                text = text.replace(pins[name]["commit"], sha)
            (root / path).write_text(text, encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
        subprocess.run(["blood", "pkg", "lock"], cwd=root, env=env, check=True, timeout=240)
        return (root / "package.lock").read_text(encoding="utf-8")


def comparison(files, name, head, release):
    url = "https://github.com/" + name
    if name == COMPILER:
        tag = "v" + one(r'ANOMALY_BLOOD_VERSION: "([0-9.]+)"', files[CI])
        return f"Compiler {tag}" if release and release["tagName"] == tag else f"Review compiler {tag}"
    if name == BOOTSTRAP:
        pin = one(r'BLOOD_COMMIT: "(' + SHA + ')"', files[CI])
    else:
        line = row(files[NOTICES], f"github.com/{name})")
        pin = re.search(SHA, line)
        if pin is None:
            return "No pinned revision"
        pin = pin.group()
    if pin == head:
        return "Matches reference"
    return f"[Compare from {pin[:8]}]({url}/compare/{pin}...{head})"


def report(files, data):
    lines = ["# Component watch", "",
             "The [update workflow](../.github/workflows/components.yml) checks these repositories daily. "
             "The snapshot lists upstream activity. Reviewed versions and integration boundaries are in "
             "[the notices](../THIRD_PARTY_NOTICES.md). An upstream change alone does not prove compatibility.",
             "", "| Project | Integration | Latest release | Default branch | Synorgy reference |",
             "|---|---|---|---|---|"]
    direct = {p["repo"] for n, p in check(files).items() if n in DIRECT}
    for name, info in sorted(data.items(), key=lambda item: item[0].lower()):
        sha = info["defaultBranchRef"]["target"]["oid"]
        kind = "Linked package" if name in direct else "External"
        if name in (COMPILER, BOOTSTRAP):
            kind = "Compiler and transitive bitmap" if name == COMPILER else "Pawl bootstrap"
        elif name == DB:
            kind = "External, live Linux test"
        elif name in ("juliomatcom/xade-code", "ag-ui-protocol/ag-ui"):
            kind = "Protocol only"
        if info["isArchived"]:
            kind += " (archived)"
        url = "https://github.com/" + name
        release = info["latestRelease"]
        link = "—"
        if release:
            tag = release["tagName"]
            link = f"[`{tag}`]({url}/releases/tag/{tag})"
        ref = comparison(files, name, sha, release)
        lines.append(f"| [{name}]({url}) | {kind} | {link} | [`{sha[:8]}`]({url}/commit/{sha}) | {ref} |")
    return "\n".join(lines) + "\n"


def prepare(files, data):
    changes = {}
    pins = check(files)
    for name in DIRECT:
        pin = pins[name]
        info = data[pin["repo"]]
        sha = info["defaultBranchRef"]["target"]["oid"]
        approve_source(info, pin["license"], pin["commit"], sha)
        if sha != pin["commit"]:
            changes[name] = sha
    if changes:
        sync(files, changes, resolve(files, changes))
    update_db(files, data[DB])
    check(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "scan", "prepare"])
    parser.add_argument("--snapshot", action="store_true", help="also refresh docs/COMPONENTS.md")
    args = parser.parse_args()
    files = read_files(Path.cwd())
    check(files)
    print("Verified package revisions, notices, doctor metadata and BloodDB pin")
    if args.command == "check":
        return
    data = upstreams(repositories(files))
    original = files.copy()
    summary = report(files, data)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
            stream.write(summary)
    else:
        print(summary)
    if args.command == "scan":
        return
    prepare(files, data)
    if args.snapshot or original != files:
        files[WATCH] = report(files, data)
    for path, text in files.items():
        if original.get(path) != text:
            Path(path).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
