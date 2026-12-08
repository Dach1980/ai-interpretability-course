#!/usr/bin/env bash
# Offline packaging from authenticated, clean local Git checkouts.
# No production access, no Actions artifacts, no credentials in archives.
set -Eeuo pipefail
umask 077
if [ "$#" -ne 4 ]; then
  echo "Usage: $0 FRONTEND_CHECKOUT FRONTEND_SHA BACKEND_CHECKOUT NEW_OUTPUT_DIR" >&2
  exit 2
fi
FRONT=$(realpath "$1")
FSHA=$2
BACK=$(realpath "$3")
BSHA=be46a4c1db3d22bdb434653ad703f377773fa096
OUT=$(realpath -m "$4")
[[ "$FSHA" =~ ^[0-9a-f]{40}$ ]]
test ! -e "$OUT"
for repo in "$FRONT" "$BACK"; do
  test -z "$(git -C "$repo" status --porcelain)"
  test "$(git -C "$repo" rev-parse --show-toplevel)" = "$repo"
  [[ "$OUT/" != "$repo/"* ]]
done
test "$(git -C "$FRONT" rev-parse HEAD)" = "$FSHA"
test "$(git -C "$BACK" rev-parse HEAD)" = "$BSHA"
git -C "$FRONT" merge-base --is-ancestor ade8eb92c66fbf642f3e35d6026c1a3b510ac806 "$FSHA"
mkdir -m 700 "$OUT"
python3 "$FRONT/scripts/deploy/build-release.py" "$OUT/frontend"
python3 "$FRONT/scripts/deploy/verify-release.py" "$OUT/frontend"
mkdir "$OUT/backend"
git -C "$BACK" archive "$BSHA" auth-mvp | tar -x -C "$OUT/backend"
python3 - "$OUT" "$FSHA" "$BSHA" <<'PY'
import hashlib,json,sys,zipfile
from pathlib import Path
out=Path(sys.argv[1])
backend=out/"backend"
files={}
for p in sorted((backend/"auth-mvp").rglob("*")):
    assert not p.is_symlink()
    if p.is_file():
        files[p.relative_to(backend).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
(backend/"release.json").write_text(json.dumps({"commit":sys.argv[3],"files":files},indent=2)+"\n")
for folder,sha,prefix in [("frontend",sys.argv[2],"beget-release"),("backend",sys.argv[3],"django-source")]:
    root=out/folder
    manifest=json.loads((root/"release.json").read_text())
    assert manifest["commit"]==sha
    archive=out/f"{prefix}-{sha}.zip"
    with zipfile.ZipFile(archive,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            assert not p.is_symlink()
            if p.is_file(): z.write(p,p.relative_to(root).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for name,digest in manifest["files"].items():
            path=("public/"+name) if folder=="frontend" else name
            assert hashlib.sha256(z.read(path)).hexdigest()==digest
    digest=hashlib.sha256(archive.read_bytes()).hexdigest()
    (out/(archive.name+".sha256")).write_text(f"{digest}  {archive.name}\n")
    print(archive.name,digest)
PY
echo "LOCAL_PACKAGING=PASS"
