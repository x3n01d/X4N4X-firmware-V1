#!/usr/bin/env python3
"""Manual X4N4X (UV-K5 V1) firmware builder.

Usage:
    python3 build_x4n4x.py            # clean build in Docker
    python3 build_x4n4x.py --no-clean # incremental build
    python3 build_x4n4x.py --no-docker

The script always writes firmware.packed.bin-style output to
compiled-firmware/x4n4x-<date>-<time>.packed.bin and prints its SHA256.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
TARGET = "x4n4x"
DOCKER_IMAGE = "uvk5"
OUT_DIR = ROOT / "compiled-firmware"


def run(cmd: list[str], *, cwd: pathlib.Path = ROOT) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=str(cwd), check=True)


def docker_make(args: list[str]) -> None:
    run([
        "docker", "run", "--rm",
        "-v", f"{ROOT}:/app",
        "-w", "/app",
        DOCKER_IMAGE,
        "make",
        *args,
    ])


def main() -> int:
    parser = argparse.ArgumentParser(description="Build X4N4X firmware for UV-K5 V1")
    parser.add_argument("--no-clean", action="store_true", help="do not run make clean first")
    parser.add_argument("--no-docker", action="store_true", help="use the host toolchain")
    parser.add_argument("-j", "--jobs", default="4", help="parallel make jobs (default: 4)")
    args = parser.parse_args()

    if not args.no_clean:
        if args.no_docker:
            run(["make", "clean"])
        else:
            docker_make(["clean"])

    build_args = [f"-j{args.jobs}"]
    if args.no_docker:
        run(["make", *build_args])
    else:
        docker_make(build_args)

    packed = ROOT / f"{TARGET}.packed.bin"
    if not packed.exists():
        print(f"ERROR: {packed} was not produced", file=sys.stderr)
        return 1

    if args.no_docker:
        run(["arm-none-eabi-size", TARGET])
    else:
        run([
            "docker", "run", "--rm",
            "-v", f"{ROOT}:/app",
            "-w", "/app",
            DOCKER_IMAGE,
            "arm-none-eabi-size", TARGET,
        ])

    OUT_DIR.mkdir(exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    dst = OUT_DIR / f"{TARGET}-{stamp}.packed.bin"
    shutil.copy2(packed, dst)

    digest = hashlib.sha256(dst.read_bytes()).hexdigest().upper()
    print(f"\npacked : {packed}")
    print(f"copy   : {dst}")
    print(f"size   : {dst.stat().st_size} bytes")
    print(f"sha256 : {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
