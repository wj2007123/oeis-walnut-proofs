"""
Standalone One-Command Verifier for All 4 Walnut 8 Proof Scripts (83 TRUE Theorems).

Zero external Python dependencies (Python 3.10+ standard library only).

Usage:
  python verify_all.py --walnut-dir /path/to/Walnut
  python verify_all.py                  # auto-detects ./Walnut, ../Walnut, or $WALNUT_DIR
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

BUNDLE_DIR = Path(__file__).resolve().parent

EXPECTED_COUNTS = [
    ("01_A328190_A328196.walnut", 21, "A328190 & A328196 (Sloane 2019, 22-state msd_2)"),
    ("02_A297469_A298468.walnut", 22, "A297469 & A298468 (Sloane/Kimberling, 11/10/8-state msd_2)"),
    ("03_A060144.walnut",         17, "A060144 RUNS transform (Sloane Mar 2025, 9-state msd_fib)"),
    ("04_A163801_A163873.walnut", 23, "A163801 & A163873 Hofstadter (26 & 40-state msd_fib)"),
]


def find_walnut_dir(explicit: str | None) -> Path:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit))
    env_dir = os.environ.get("WALNUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([BUNDLE_DIR / "Walnut", BUNDLE_DIR.parent / "Walnut"])
    for c in candidates:
        if (c / "target" / "Walnut-all.jar").exists():
            return c.resolve()
    raise FileNotFoundError(
        "Could not locate Walnut/target/Walnut-all.jar.\n"
        "Clone and build Walnut 8 from https://github.com/Walnut-Theorem-Prover/Walnut,\n"
        "then pass --walnut-dir /path/to/Walnut (or set WALNUT_DIR)."
    )


def find_java_exe(explicit: str | None, walnut_dir: Path) -> str:
    if explicit:
        return explicit
    # Check local tools/jdk* next to Walnut (portable setup)
    for tools_dir in (BUNDLE_DIR / "tools", walnut_dir.parent / "tools"):
        if tools_dir.exists():
            for cand in sorted(tools_dir.glob("jdk*/bin/java.exe")):
                return str(cand)
            for cand in sorted(tools_dir.glob("jdk*/bin/java")):
                return str(cand)
    jhome = os.environ.get("JAVA_HOME")
    if jhome:
        exe = Path(jhome) / "bin" / ("java.exe" if os.name == "nt" else "java")
        if exe.exists():
            return str(exe)
    found = shutil.which("java")
    if found:
        return found
    raise FileNotFoundError("Java 17+ not found. Install JDK 17+ or pass --java /path/to/java.")


def run_walnut_script(
    java_exe: str,
    walnut_dir: Path,
    commands: list[str],
    timeout_sec: int = 300,
    max_heap_mb: int = 4096,
) -> tuple[list[str], list[str], float, str]:
    jar_path = walnut_dir / "target" / "Walnut-all.jar"
    stdin_payload = "\n".join(commands + ["quit;"]) + "\n"

    t0 = time.perf_counter()
    proc = subprocess.run(
        [java_exe, f"-Xmx{max_heap_mb}m", "-jar", str(jar_path)],
        input=stdin_payload,
        text=True,
        capture_output=True,
        cwd=str(walnut_dir),
        timeout=timeout_sec,
        encoding="utf-8",
        errors="replace",
    )
    elapsed = time.perf_counter() - t0

    verdicts: list[str] = []
    errors: list[str] = []
    for line in proc.stdout.splitlines():
        s = line.strip()
        if s in ("TRUE", "FALSE"):
            verdicts.append(s)
        elif re.search(r"error|exception|invalid|syntax|cannot|failed", s, re.IGNORECASE):
            errors.append(s)
    for line in proc.stderr.splitlines():
        s = line.strip()
        if not s or s.startswith("SLF4J(") or "slf4j.org/codes.html" in s:
            continue
        errors.append(f"[stderr] {s}")

    return verdicts, errors, elapsed, proc.stdout


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify all 83 Walnut 8 OEIS theorems.")
    parser.add_argument("--walnut-dir", default=None, help="Path to built Walnut 8 repository.")
    parser.add_argument("--java", default=None, help="Path to Java 17+ executable.")
    parser.add_argument("--max-heap-mb", type=int, default=4096)
    args = parser.parse_args()

    walnut_dir = find_walnut_dir(args.walnut_dir)
    java_exe = find_java_exe(args.java, walnut_dir)

    auto_dst = walnut_dir / "Automata Library"
    for f in (BUNDLE_DIR / "automata").glob("*.txt"):
        shutil.copy2(f, auto_dst / f.name)

    total_true = 0
    t_all = time.perf_counter()
    print("=" * 78)
    print("INDEPENDENT WALNUT 8 VERIFICATION OF ALL 4 PROOF SCRIPTS")
    print("=" * 78)
    for fname, expected, desc in EXPECTED_COUNTS:
        raw_lines = (BUNDLE_DIR / "walnut_scripts" / fname).read_text(encoding="utf-8").splitlines()
        cmds = [ln.strip() for ln in raw_lines if ln.strip() and not ln.strip().startswith("#")]
        verdicts, errors, elapsed, stdout = run_walnut_script(
            java_exe, walnut_dir, cmds, max_heap_mb=args.max_heap_mb
        )
        ok = (not errors) and (verdicts == ["TRUE"] * expected)
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {fname:28s} | {len(verdicts):2d}/{expected:2d} TRUE | {elapsed:5.2f}s | {desc}")
        if not ok:
            print("    ERRORS:", errors)
            print("    VERDICTS:", verdicts)
            print(stdout[-2000:])
            sys.exit(1)
        total_true += len(verdicts)

    print("-" * 78)
    print(f"ALL {total_true}/{total_true} FORMAL WALNUT 8 THEOREMS VERIFIED TRUE in {time.perf_counter()-t_all:.2f}s!")
    print("=" * 78)


if __name__ == "__main__":
    main()
