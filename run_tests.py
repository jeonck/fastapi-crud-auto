#!/usr/bin/env python3
import os
import subprocess
import sys

os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"


def run_tests():
    try:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "tests/",
                "-v",
                "--disable-warnings",
                "-p",
                "no:cacheprovider",
            ],
            capture_output=True,
            text=True,
        )

        print("STDOUT:")
        print(result.stdout)

        if result.stderr:
            print("STDERR:")
            print(result.stderr)

        return result.returncode == 0

    except Exception as e:
        print(f"테스트 실행 중 오류 발생: {e}")
        return False


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
