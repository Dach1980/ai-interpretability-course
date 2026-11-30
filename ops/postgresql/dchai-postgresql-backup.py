#!/usr/bin/python3
import datetime as dt
import fcntl
import hashlib
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile
from zoneinfo import ZoneInfo

os.umask(0o077)
if os.geteuid() != 0:
    raise SystemExit("ROOT_REQUIRED")

base = Path("/var/backups/dchai/postgresql")

def private_dir(path):
    path.mkdir(mode=0o700, exist_ok=True)
    s = path.lstat()
    if not stat.S_ISDIR(s.st_mode) or s.st_uid != 0 or stat.S_IMODE(s.st_mode) != 0o700:
        raise RuntimeError(f"UNSAFE_DIRECTORY={path}")

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def verify(path):
    private_dir(path)
    archive = path / "dch_school.dump"
    sums = path / "SHA256SUMS"
    for f in (archive, sums):
        s = f.lstat()
        if not stat.S_ISREG(s.st_mode) or s.st_uid != 0 or stat.S_IMODE(s.st_mode) != 0o600:
            raise RuntimeError(f"UNSAFE_FILE={f}")
    if sums.read_text() != digest(archive) + "  dch_school.dump\n":
        raise RuntimeError(f"CHECKSUM_FAILED={path}")
    subprocess.run(["/usr/bin/pg_restore", "--list", str(archive)],
                   stdout=subprocess.DEVNULL, check=True, timeout=60)

def publish(parent, name, source=None):
    target = parent / name
    if target.exists() or target.is_symlink():
        verify(target)
        return target
    if shutil.disk_usage(base).free < 1024**3:
        raise RuntimeError("FREE_DISK_BELOW_1_GIB")
    with tempfile.TemporaryDirectory(prefix=".stage-", dir=parent) as tmp:
        stage = Path(tmp) / "snapshot"
        private_dir(stage)
        archive = stage / "dch_school.dump"
        if source is None:
            with archive.open("xb") as f:
                subprocess.run([
                    "/usr/sbin/runuser", "-u", "dch_backup", "--",
                    "/usr/bin/env", "-i", "PATH=/usr/bin:/bin",
                    "/usr/bin/pg_dump", "--no-password",
                    "--host=/var/run/postgresql", "--port=5432",
                    "--username=dch_backup", "--dbname=dch_school",
                    "--format=custom", "--compress=6",
                    "--lock-wait-timeout=30s"],
                    stdout=f, check=True, timeout=1200)
                f.flush()
                os.fsync(f.fileno())
        else:
            shutil.copyfile(source / "dch_school.dump", archive)
            with archive.open("rb") as f:
                os.fsync(f.fileno())
        sums = stage / "SHA256SUMS"
        with sums.open("x") as f:
            f.write((source / "SHA256SUMS").read_text() if source is not None
                    else digest(archive) + "  dch_school.dump\n")
            f.flush()
            os.fsync(f.fileno())
        verify(stage)
        stage.rename(target)
        fd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    return target

def prune(parent, pattern, keep):
    entries = []
    for p in parent.iterdir():
        if re.fullmatch(pattern, p.name):
            verify(p)
            entries.append(p)
    for p in sorted(entries)[:-keep]:
        shutil.rmtree(p)
        print(f"PRUNED={p.name}")

private_dir(base.parent)
private_dir(base)
with (base / ".lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    daily, weekly = base / "daily", base / "weekly"
    private_dir(daily)
    private_dir(weekly)
    now = dt.datetime.now(ZoneInfo("Asia/Vladivostok"))
    iso = now.isocalendar()
    day = publish(daily, now.date().isoformat())
    week = publish(weekly, f"{iso.year:04d}-W{iso.week:02d}", day)
    prune(daily, r"\d{4}-\d{2}-\d{2}", 7)
    prune(weekly, r"\d{4}-W\d{2}", 4)
    print(f"DAILY={day.name}")
    print(f"WEEKLY={week.name}")
    print(f"ARCHIVE_BYTES={(day / 'dch_school.dump').stat().st_size}")
    print("POSTGRESQL_BACKUP=PASS")
