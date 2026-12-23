"""Shared by switch and apps: write files without losing what the user had there."""
import hashlib, json, os, pathlib, shutil, sys, time

OURS = pathlib.Path.home() / ".local/state/sand-glass/ours.json"  # checksum of every file as we installed it


def attempt(what, step, *args):
    """One app's trouble must not stop the others."""
    try:
        step(*args)
        return True
    except Exception as error:
        print(f"Sand Glass: {what} was skipped: {error}", file=sys.stderr)
        return False


def read(path):
    return path.read_text(errors="surrogateescape") if path.exists() else ""


def replace(path, text):
    """All or nothing: a full disk or a power cut leaves the old file. Links stay links."""
    path = path.resolve()
    mode = path.stat().st_mode if path.exists() else 0o600
    new = path.with_name(path.name + ".sand-glass-new")
    try:
        new.write_text(text, errors="surrogateescape")
        os.chmod(new, mode & 0o777)
        os.replace(new, path)
    finally:
        new.unlink(missing_ok=True)


def put(source, to):
    """Install one of our files. A file there that is not as we left it is the user's: it is kept next to it."""
    try:
        ours = json.loads(OURS.read_text())
    except (OSError, ValueError):
        ours = {}
    data = source.read_bytes()
    if to.is_symlink() or (to.exists() and to.read_bytes() != data and hashlib.sha256(to.read_bytes()).hexdigest() != ours.get(str(to))):
        kept = to.with_name(to.name + ".before-sand-glass")
        if kept.exists() or kept.is_symlink():
            kept = to.with_name(f"{to.name}.before-sand-glass-{time.strftime('%Y%m%d-%H%M%S')}")
        to.rename(kept)
        print(f"Sand Glass: your {to} was changed since, it is kept as {kept.name}")
    to.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, to)
    ours[str(to)] = hashlib.sha256(data).hexdigest()
    OURS.parent.mkdir(parents=True, exist_ok=True)
    OURS.write_text(json.dumps(ours, indent=1))
