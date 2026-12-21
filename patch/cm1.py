#!/usr/bin/env python3
"""
Witcher Launcher - Winlator Patch Part 1/2
============================================
Patches settings.gradle.kts and build.gradle.kts for the Witcher Launcher.
Part 1 handles Gradle configuration files.
Part 2 (cm2.py) handles Java source patches.

Usage:
    python3 apply.py <project_root> [--dry-run]
"""

import argparse
import re
import sys
from pathlib import Path


# ──────────────────────────── Constants ────────────────────────────

GRADLE_SETTINGS_FILE = "settings.gradle.kts"
BUILD_GRADLE_FILE = "build.gradle.kts"

# Gradle plugin versions used by Winlator
WINLATOR_PLUGIN_VERSION = "1.5.0"
KOTLIN_ANDROID_VERSION = "1.9.10"

# Target package name for the Witcher Launcher build
TARGET_PACKAGE_NAME = "com.witcher.launcher"

# Android SDK requirements
MIN_SDK = 24
TARGET_SDK = 34
COMPILE_SDK = 34


# ──────────────────────────── Helpers ──────────────────────────────

def log(msg: str) -> None:
    """Print a progress message."""
    print(f"[PATCH] {msg}")


def fail(msg: str) -> None:
    """Print an error and exit."""
    print(f"[ERROR] {msg}", file=sys.stderr)
    sys.exit(1)


def read_file(path: Path) -> str:
    """Read a UTF-8 text file."""
    return path.read_text(encoding="utf-8")


def write_file(path: Path, content: str) -> None:
    """Write UTF-8 text to a file."""
    path.write_text(content, encoding="utf-8")


def find_project_subdir(root: Path) -> Path:
    """
    Locate the Android project sub-directory inside the cloned repo.
    Winlator keeps its Android app under 'app/' at the repo root.
    Returns the path to the directory containing settings.gradle.kts.
    """
    # Try common locations
    candidates = [
        root / "app",
        root / "winlator-app" / "app",
        root,
    ]
    for cand in candidates:
        if (cand / GRADLE_SETTINGS_FILE).exists():
            return cand
    raise FileNotFoundError(
        f"{GRADLE_SETTINGS_FILE} not found in expected locations under {root}"
    )


# ──────────────────────────── Patches ──────────────────────────────

def patch_settings_gradle(project_dir: Path, dry_run: bool) -> bool:
    """
    Patch settings.gradle.kts:
      - Rename the root project to 'WitcherLauncher'
      - Ensure ':app' module is included
    """
    path = project_dir / GRADLE_SETTINGS_FILE
    if not path.exists():
        log(f"Skipping {GRADLE_SETTINGS_FILE} (not found)")
        return False

    original = read_file(path)
    patched = original

    # Rename rootProject.name if present
    if "rootProject.name" in patched:
        patched = re.sub(
            r'rootProject\.name\s*=\s*".*?"',
            f'rootProject.name = "{TARGET_PACKAGE_NAME.split(".")[0].capitalize()}"',
            patched,
        )
    else:
        patched += f'\n\nrootProject.name = "{TARGET_PACKAGE_NAME.split(".")[0].capitalize()}"\n'

    # Ensure include(":app") exists
    if 'include(":app")' not in patched and "include(\":app\")" not in patched:
        patched += '\ninclude(":app")\n'

    if patched != original:
        log(f"Patched {GRADLE_SETTINGS_FILE}")
        if not dry_run:
            write_file(path, patched)
        return True

    log(f"No changes needed for {GRADLE_SETTINGS_FILE}")
    return False


def patch_build_gradle_app(project_dir: Path, dry_run: bool) -> bool:
    """
    Patch app/build.gradle.kts:
      - Set applicationId to com.witcher.launcher
      - Set versionName to "1.0-Witcher"
      - Ensure minSdk/targetSdk/compileSdk are set correctly
    """
    path = project_dir / "app" / BUILD_GRADLE_FILE
    if not path.exists():
        # Fallback: look for build.gradle.kts directly under project dir
        path = project_dir / BUILD_GRADLE_FILE
    if not path.exists():
        log("Skipping build.gradle.kts (not found)")
        return False

    original = read_file(path)
    patched = original

    # Replace applicationId
    if "applicationId" in patched:
        patched = re.sub(
            r'applicationId\s*=\s*".*?"',
            f'applicationId = "{TARGET_PACKAGE_NAME}"',
            patched,
        )
    else:
        # Insert after android { block opening
        patched = patched.replace(
            "android {\n",
            f'android {{\n    namespace = "{TARGET_PACKAGE_NAME}"\n',
            1,
        )

    # Replace versionName
    if "versionName" in patched:
        patched = re.sub(
            r'versionName\s*=\s*".*?"',
            'versionName = "1.0-Witcher"',
            patched,
        )

    # Update minSdk
    if "minSdk" in patched:
        patched = re.sub(r'minSdk\s*=\s*\d+', f'minSdk = {MIN_SDK}', patched)

    # Update targetSdk
    if "targetSdk" in patched:
        patched = re.sub(r'targetSdk\s*=\s*\d+', f'targetSdk = {TARGET_SDK}', patched)

    # Update compileSdk
    if "compileSdk" in patched:
        patched = re.sub(r'compileSdk\s*=\s*\d+', f'compileSdk = {COMPILE_SDK}', patched)

    if patched != original:
        log(f"Patched {path.relative_to(project_dir)}")
        if not dry_run:
            write_file(path, patched)
        return True

    log(f"No changes needed for {path.relative_to(project_dir)}")
    return False
