#!/usr/bin/env python3
"""
install_audaMCP.py — Installer for audaMcp (Audacity MCP Server).

Installs the audaMcp audio engineering MCP server with optional ML features.
Handles pip installation, dependency resolution, and configuration.

Usage:
    python install_audaMCP.py [options]

Options:
    --ml          Install ML features (Demucs stem separation)
    --ml-dfn      Install DeepFilterNet denoising
    --all         Install all features
    --user        Install to user directory
    --upgrade     Upgrade existing installation
    --check       Check installed status only
"""

from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Optional


def run(cmd: list[str], check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    """Run a subprocess and return the result."""
    print(f"  > {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=capture, text=True)
    if check and result.returncode != 0:
        print(f"  ERROR: {result.stderr or result.stdout}")
        sys.exit(1)
    return result


def find_python() -> str:
    """Find the best Python executable."""
    candidates = [sys.executable, "python3", "python"]
    for c in candidates:
        if c:
            return c
    print("ERROR: Python not found")
    sys.exit(1)


def check_installed(python: str) -> dict:
    """Check what's currently installed."""
    status = {"audamcp": False, "torch": False, "demucs": False, "deepfilternet": False}
    
    result = subprocess.run(
        [python, "-c", "import audamcp; print(audamcp.__version__)"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        status["audamcp"] = result.stdout.strip()
    
    for key in ("torch", "demucs", "deepfilternet"):
        result = subprocess.run(
            [python, "-c", f"import {key}; print(getattr({key}, '__version__', 'installed'))"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            status[key] = result.stdout.strip()
    
    return status


def install(python: str, *, ml: bool = False, ml_dfn: bool = False, 
            user: bool = False, upgrade: bool = False) -> None:
    """Install audaMcp with optional features."""
    print("=" * 60)
    print("  audaMcp Installer")
    print("=" * 60)
    
    status = check_installed(python)
    print(f"\nCurrent status:")
    for k, v in status.items():
        print(f"  {k}: {v if v else 'not installed'}")
    
    # Determine extras
    extras = []
    if ml:
        extras.append("ml")
    if ml_dfn:
        extras.append("ml-dfn")
    if not extras and not ml and not ml_dfn:
        extras.append("core")
    
    # Build pip command
    pkg = "audamcp"
    if extras and extras != ["core"]:
        pkg = f"audamcp[{','.join(extras)}]"
    elif extras == ["core"]:
        pkg = "audamcp"
    
    cmd = [python, "-m", "pip", "install"]
    if user:
        cmd.append("--user")
    if upgrade:
        cmd.append("--upgrade")
    cmd.append(pkg)
    
    print(f"\nInstalling: {pkg}")
    run(cmd, check=False)
    
    # Verify
    print("\nVerifying installation...")
    status = check_installed(python)
    print(f"\nFinal status:")
    for k, v in status.items():
        print(f"  {k}: {v if v else 'NOT INSTALLED'}")
    
    print("\n" + "=" * 60)
    print("  Installation complete!")
    print("=" * 60)
    
    if not status["audamcp"]:
        print("\nWARNING: audamcp core not installed.")
        print("Try: pip install audamcp")
    
    print("\nTo register as MCP server, add to your MCP config:")
    print(f'  "audamcp": {{ "command": "{python}", "args": ["-m", "audamcp"] }}')
    
    print("\nTo use as CLI:")
    print("  auda health")
    print("  auda --help")


def main() -> None:
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Installer for audaMcp (Audacity MCP Server)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python install_audaMCP.py              # Core only
    python install_audaMCP.py --ml         # Core + Demucs stems
    python install_audaMCP.py --ml-dfn     # Core + DeepFilterNet denoise
    python install_audaMCP.py --all        # Everything
    python install_audaMCP.py --check      # Status only
"""
    )
    parser.add_argument("--ml", action="store_true", help="Install ML features (Demucs)")
    parser.add_argument("--ml-dfn", action="store_true", help="Install DeepFilterNet")
    parser.add_argument("--all", action="store_true", help="Install all features")
    parser.add_argument("--user", action="store_true", help="Install to user directory")
    parser.add_argument("--upgrade", action="store_true", help="Upgrade existing")
    parser.add_argument("--check", action="store_true", help="Check status only")
    parser.add_argument("--python", default=None, help="Python executable path")
    
    args = parser.parse_args()
    
    python = args.python or find_python()
    
    if args.check:
        status = check_installed(python)
        print(json.dumps(status, indent=2))
        return
    
    if args.all:
        args.ml = True
        args.ml_dfn = True
    
    install(python, ml=args.ml, ml_dfn=args.ml_dfn, 
            user=args.user, upgrade=args.upgrade)


if __name__ == "__main__":
    main()
