"""Paired sabotage test harness (MT-424) for cert_two_delta.c."""
import shutil
import subprocess
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
SRC = CODE_DIR / "cert_two_delta.c"

EXPECTED_DIAGNOSTICS = {
    1: "FAIL: pi enclosure invalid",
    2: "FAIL: c=0 curvature bound failed",
    3: "FAIL: root bracket failed at Q=2.0",
    4: "FAIL: partition threshold check at Q=2",
    5: "FAIL: exp(-1) Taylor remainder cross-check disjoint",
}


def main():
    build_dir = CODE_DIR / ".sabotage_build"
    build_dir.mkdir(exist_ok=True)
    bin_path = build_dir / "cert_test"
    try:
        subprocess.run(
            [
                "gcc",
                "-std=c99",
                "-Wall",
                "-Wextra",
                "-Werror",
                "-frounding-math",
                "-ffp-contract=off",
                "-mno-fma",
                "-fno-builtin",
                "-O2",
                str(SRC),
                "-o",
                str(bin_path),
            ],
            check=True,
        )
        control = subprocess.run([str(bin_path)], capture_output=True, text=True)
        if control.returncode != 0:
            raise RuntimeError(f"unsabotaged control failed (rc={control.returncode}): {control.stdout}\n{control.stderr}")
        for mutant_id, expected_diag in EXPECTED_DIAGNOSTICS.items():
            mutant = subprocess.run(
                [str(bin_path), f"--sabotage={mutant_id}"],
                capture_output=True,
                text=True,
            )
            if mutant.returncode != 1:
                raise RuntimeError(f"sabotaged mutant {mutant_id} returned {mutant.returncode} != 1")
            if expected_diag not in mutant.stdout:
                raise RuntimeError(
                    f"sabotaged mutant {mutant_id} missing expected diagnostic {expected_diag!r}; got: {mutant.stdout!r}"
                )
        print("PASS: unsabotaged control passed and 5/5 sabotaged mutants rejected with expected diagnostics")
    finally:
        shutil.rmtree(build_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
