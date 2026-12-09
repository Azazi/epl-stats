"""Characterization test: app.py's stdout must not change.

The golden file was captured on the runtime pins in requirements.txt at the
time this test was added. It depends on the committed cache/ pages; if they
are ever removed, replace this test with a reduced fixture.
"""
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
GOLDEN = REPO_ROOT / "tests" / "golden" / "app_output.txt"
UNREACHABLE_PROXY = "http://127.0.0.1:9"


# Variables that could re-route traffic or change the output; matched
# case-insensitively because requests and urllib honour both spellings.
_INHERITED_VARIABLES_TO_DROP = {
    "http_proxy",
    "https_proxy",
    "all_proxy",
    "no_proxy",
    "pythonwarnings",
}


def _offline_environment() -> dict[str, str]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if key.lower() not in _INHERITED_VARIABLES_TO_DROP
    }
    for name in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        environment[name] = UNREACHABLE_PROXY
    environment["NO_PROXY"] = environment["no_proxy"] = ""
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    return environment


def test_given_committed_cache_when_app_runs_then_stdout_matches_golden(
) -> None:
    # Arrange: any network attempt fails fast through the dead proxy.
    environment = _offline_environment()

    # Act
    completed = subprocess.run(
        [sys.executable, "app.py"],
        cwd=REPO_ROOT,
        env=environment,
        capture_output=True,
        timeout=120,
        check=False,
    )

    # Assert
    assert completed.returncode == 0, completed.stderr.decode(
        "utf-8", "replace"
    )
    assert b"from the web" not in completed.stderr
    assert completed.stdout == GOLDEN.read_bytes()
