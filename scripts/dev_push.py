# scripts/dev_push.py
import re, shutil, subprocess, sys, time
from pathlib import Path


def main(builtin_dir: str):
    root = Path(__file__).resolve().parents[1]
    dist = root / "dist"
    shutil.rmtree(dist, ignore_errors=True)

    stamp = time.strftime("%Y%m%d%H%M%S")
    pp = root / "pyproject.toml"
    txt = pp.read_text()
    # base = re.search(r'version\s*=\s*"(\d+\.\d+\.\d+)', txt).group(1)
    # print("base ------->")
    dev_ver = f"fabric_personal-.dev{stamp}"
    pp.write_text(
        re.sub(r'version\s*=\s*"[^"]+"', f'version = "{dev_ver}"', txt, count=1)
    )
    try:
        subprocess.run([sys.executable, "-m", "build", "--wheel"], cwd=root, check=True)
    finally:
        pp.write_text(txt)  # restore the real version

    target = Path(builtin_dir)
    for old in target.glob("fabric_personal-*.whl"):
        old.unlink()
    whl = next(dist.glob("*.whl"))
    shutil.copy(whl, target / whl.name)
    print(f'%pip install "builtin/{whl.name}"')


if __name__ == "__main__":
    main(sys.argv[1])
