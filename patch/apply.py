#!/usr/bin/env python3
"""Apply source patch, resolve dependencies, and assemble the Android APK."""
import os
import re
import shutil
import subprocess
import sys
import zipfile


def run(cmd, cwd=None, check=True):
    print(f"$ {' '.join(cmd)}")
    return subprocess.run(
        cmd,
        cwd=cwd,
        env=os.environ.copy(),
        check=check,
    )


def extract_zip(src, dest):
    with zipfile.ZipFile(src, "r") as zf:
        zf.extractall(dest)
    # Find the top-level project folder
    entries = [e for e in os.listdir(dest) if os.path.isdir(os.path.join(dest, e))]
    if len(entries) == 1:
        inner = os.path.join(dest, entries[0])
        shutil.move(inner, os.path.join(dest, "."))
    elif entries:
        # Merge multiple top-level dirs into dest
        for e in entries:
            p = os.path.join(dest, e)
            for item in os.listdir(p):
                shutil.move(os.path.join(p, item), dest)
            os.rmdir(p)


def apply_patch_to_build_gradle(project_dir):
    """Patch build.gradle to remove Play Services dependency and set compileSdk."""
    bg_path = os.path.join(project_dir, "build.gradle")
    if not os.path.exists(bg_path):
        print("WARN: build.gradle not found, skipping patch")
        return
    with open(bg_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()
    original = content
    # Remove play-services-vision dependency
    content = re.sub(
        r'\s*implementation\s+[\'"]com\.google\.android\.gms:play-services-vision[^\'"]*[\'"]',
        "",
        content,
    )
    # Set compileSdkVersion to 34
    content = re.sub(
        r'compileSdkVersion\s+\d+',
        'compileSdkVersion 34',
        content,
    )
    if content != original:
        with open(bg_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Patched build.gradle: removed play-services-vision, set compileSdkVersion 34")
    else:
        print("build.gradle did not need changes")


def main():
    workdir = os.getcwd()
    src_zip = os.path.join(workdir, "source.zip")
    if not os.path.exists(src_zip):
        print(f"ERROR: {src_zip} not found. Download it first.")
        sys.exit(1)

    project_dir = os.path.join(workdir, "project")
    os.makedirs(project_dir, exist_ok=True)
    extract_zip(src_zip, project_dir)
    print(f"Extracted project to {project_dir}")

    apply_patch_to_build_gradle(project_dir)

    # Configure gradlew permissions
    gw = os.path.join(project_dir, "gradlew")
    if os.path.exists(gw):
        os.chmod(gw, 0o755)

    # Build the release APK
    run(["./gradlew", "assembleRelease"], cwd=project_dir)

    apk_paths = [
        os.path.join(project_dir, "app", "build", "outputs", "apk", "release"),
        os.path.join(project_dir, "build", "outputs", "apk", "release"),
    ]
    apk_found = False
    for d in apk_paths:
        if os.path.isdir(d):
            for fn in os.listdir(d):
                if fn.endswith(".apk"):
                    target = os.path.join(workdir, "app-release.apk")
                    shutil.copy2(os.path.join(d, fn), target)
                    print(f"Copied {fn} -> app-release.apk")
                    apk_found = True
    if not apk_found:
        print("ERROR: No APK found after build")
        sys.exit(1)
    print("SUCCESS: APK built at app-release.apk")


if __name__ == "__main__":
    main()
