#!/usr/bin/env python3
"""Collect Stage 1 baseline environment report into docs/environment.md."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "docs" / "environment.md"


def run_cmd(cmd: list[str]) -> str:
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
        return out.strip()
    except Exception:
        return "N/A"


def read_first_line(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8").strip().splitlines()[0]
    except Exception:
        return "N/A"


def detect_os_pretty() -> str:
    os_release = Path("/etc/os-release")
    if os_release.exists():
        for line in os_release.read_text(encoding="utf-8").splitlines():
            if line.startswith("PRETTY_NAME="):
                return line.split("=", 1)[1].strip().strip('"')
    return platform.platform()


def detect_virtualization() -> str:
    signals: list[str] = []
    proc_ver = read_first_line(Path("/proc/version"))
    if "microsoft" in proc_ver.lower() or os.environ.get("WSL_DISTRO_NAME"):
        distro = os.environ.get("WSL_DISTRO_NAME", "unknown-distro")
        signals.append(f"WSL2 (distro={distro})")
    if Path("/.dockerenv").exists():
        signals.append("Container (/.dockerenv present)")
    virt = run_cmd(["systemd-detect-virt"]) if shutil.which("systemd-detect-virt") else "N/A"
    if virt not in ("N/A", "none", ""):
        signals.append(f"systemd-detect-virt={virt}")
    return ", ".join(signals) if signals else "Bare-metal or undetected"


def parse_lscpu() -> dict[str, str]:
    raw = run_cmd(["lscpu"])
    info: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info


def detect_mem_total() -> str:
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                kb = int(line.split()[1])
                return f"{kb / (1024 * 1024):.2f} GiB ({kb} kB)"
    return "N/A"


def detect_numa() -> str:
    online = read_first_line(Path("/sys/devices/system/node/online"))
    if shutil.which("numactl"):
        return f"online_nodes={online}; numactl available"
    return f"online_nodes={online} (numactl not installed)"


def detect_governor() -> str:
    gov_path = Path("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor")
    if gov_path.exists():
        return read_first_line(gov_path)
    return "N/A (cpufreq not exposed in current kernel/hypervisor)"


def detect_python_package(pkg: str) -> str:
    try:
        mod = __import__(pkg)
        return str(getattr(mod, "__version__", "installed"))
    except Exception:
        return "not installed in current interpreter"


def detect_tool(name: str, version_arg: str = "--version") -> str:
    path = shutil.which(name)
    if not path:
        return "not installed"
    out = run_cmd([name, version_arg])
    first_line = out.splitlines()[0] if out != "N/A" and out else path
    return f"{first_line} ({path})"


def main() -> None:
    lscpu_info = parse_lscpu()
    git_hash = run_cmd(["git", "-C", str(ROOT), "rev-parse", "HEAD"])
    git_dirty = run_cmd(["git", "-C", str(ROOT), "status", "--porcelain"])
    git_state = f"{git_hash} ({'dirty' if git_dirty else 'clean'})"

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines = [
        "# Stage 1 Environment Baseline",
        "",
        f"- Generated at: `{now_utc}`",
        "- Regenerate command: `make env` (or `python3 scripts/collect_env.py`)",
        f"- Git Commit: `{git_state}`",
        "",
        "## 1. OS, Kernel & Runtime Context",
        "",
        f"- OS: `{detect_os_pretty()}`",
        f"- Kernel: `{platform.release()}` (`{platform.machine()}`)",
        f"- Full `uname -a`: `{run_cmd(['uname', '-a'])}`",
        f"- Virtualization / WSL / Container: `{detect_virtualization()}`",
        "",
        "## 2. CPU, Cache, Memory & NUMA",
        "",
        f"- CPU Model: `{lscpu_info.get('Model name', 'N/A')}`",
        f"- Logical CPUs: `{lscpu_info.get('CPU(s)', 'N/A')}`",
        f"- Threads per core: `{lscpu_info.get('Thread(s) per core', 'N/A')}`",
        f"- Cores per socket: `{lscpu_info.get('Core(s) per socket', 'N/A')}`",
        f"- Sockets: `{lscpu_info.get('Socket(s)', 'N/A')}`",
        f"- L1d Cache: `{lscpu_info.get('L1d cache', lscpu_info.get('L1d', 'N/A'))}`",
        f"- L1i Cache: `{lscpu_info.get('L1i cache', lscpu_info.get('L1i', 'N/A'))}`",
        f"- L2 Cache: `{lscpu_info.get('L2 cache', lscpu_info.get('L2', 'N/A'))}`",
        f"- L3 Cache: `{lscpu_info.get('L3 cache', lscpu_info.get('L3', 'N/A'))}`",
        f"- Total Memory: `{detect_mem_total()}`",
        f"- NUMA Topology: `{detect_numa()}`",
        f"- CPU Frequency Governor: `{detect_governor()}`",
        "",
        "## 3. Compilers, Build System & Python Toolchain",
        "",
        f"- Python (`{os.path.realpath(os.sys.executable)}`): `{platform.python_version()}`",
        f"- `uv`: `{detect_tool('uv')}`",
        f"- `numpy`: `{detect_python_package('numpy')}`",
        f"- `matplotlib`: `{detect_python_package('matplotlib')}`",
        f"- `pytest`: `{detect_python_package('pytest')}`",
        f"- `g++`: `{detect_tool('g++')}`",
        f"- `clang++`: `{detect_tool('clang++')}`",
        f"- `cmake`: `{detect_tool('cmake')}`",
        f"- `ctest`: `{detect_tool('ctest')}`",
        f"- `make`: `{detect_tool('make')}`",
        "",
        "## 4. Profiling & Diagnostic Tools",
        "",
        f"- `perf`: `{detect_tool('perf')}`",
        f"- `gdb`: `{detect_tool('gdb')}`",
        f"- `valgrind`: `{detect_tool('valgrind')}`",
        f"- `nvidia-smi`: `{detect_tool('nvidia-smi', '--help') if shutil.which('nvidia-smi') else 'not installed'}`",
        "",
        "## 5. CMake Build Presets & Compile Flags",
        "",
        "| Preset | Build Type | Key Flags | Purpose |",
        "|---|---|---|---|",
        "| `release` | `Release` | `-std=c++20 -O3 -DNDEBUG -Wall -Wextra -Wpedantic` | Performance measurement |",
        "| `relwithdebinfo-o2` | `RelWithDebInfo` | `-std=c++20 -O2 -g -DNDEBUG` | `-O2` vs `-O3` & symbol inspection |",
        "| `debug` | `Debug` | `-std=c++20 -O0 -g` | Unoptimized baseline & debugging |",
        "| `asan` | `RelWithDebInfo` | `-std=c++20 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer` | Memory safety & UB checks |",
        "",
        "## 6. Known Environment Limitations",
        "",
        "- Under WSL2, `cpufreq` sysfs and hardware PMU counters (`perf`) may be unavailable or restricted; record missing metrics explicitly rather than guessing.",
        "- If Python packages (`numpy`, `matplotlib`, `pytest`) show `not installed`, run `uv sync` in the repository root and re-run `make env`.",
        "",
    ]

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote environment baseline to {OUT_PATH}")


if __name__ == "__main__":
    main()
