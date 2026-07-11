"""Start Streamlit briefly and verify the local HTTP endpoint responds."""

from __future__ import annotations

import subprocess
import sys
import time
import urllib.request


def main() -> int:
    """Run a local Streamlit startup smoke test."""
    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.headless",
            "true",
            "--server.port",
            "8502",
            "--server.address",
            "127.0.0.1",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        deadline = time.time() + 30
        while time.time() < deadline:
            if process.poll() is not None:
                break
            try:
                with urllib.request.urlopen("http://127.0.0.1:8502", timeout=2) as response:
                    print(f"streamlit_http_status {response.status}")
                    print(f"streamlit_process_running {process.poll() is None}")
                    return 0 if response.status == 200 else 1
            except Exception:
                time.sleep(1)

        output = process.stdout.read() if process.stdout else ""
        print("streamlit_http_status not reached")
        print(output[:3000])
        return 1
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)


if __name__ == "__main__":
    raise SystemExit(main())
