#!/usr/bin/env python3
"""Controller Mod Part 2: Joystick axes mapping for gamepad."""
import os
import re
import sys


def _joystick_axes(src):
    """Map joystick axes to match expected control layout."""
    src = re.sub(
        r"if\s+abs\(axis\)\s*>\s*\d+\s*:?\s*$",
        "if abs(axis) > 0.2:",
        src,
    )
    return src


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    targets = []
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            if fn.endswith(".java"):
                fp = os.path.join(dirpath, fn)
                if "Joystick" in fn or "GamePad" in fn or "gamepad" in fn.lower():
                    targets.append(fp)
    if not targets:
        print("No joystick/gamepad files found")
        return
    for fp in targets:
        with open(fp, "r") as f:
            src = f.read()
        modified = _joystick_axes(src)
        if modified != src:
            with open(fp, "w") as f:
                f.write(modified)
            print(f"Modified: {fp}")
    print(f"Controller mod part 2 done ({len(targets)} files scanned)")


if __name__ == "__main__":
    main()                                          
