#!/usr/bin/env python3

import tomllib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
HOME = pathlib.Path.home()
SPEC = tomllib.loads((HERE / "palette.toml").read_text())

R = "\x1b[0m"
SLOTS = [
    "black",
    "red",
    "green",
    "yellow",
    "blue",
    "magenta",
    "cyan",
    "white",
    "br-black",
    "br-red",
    "br-green",
    "br-yellow",
    "br-blue",
    "br-magenta",
    "br-cyan",
    "br-white",
]


def rgb(h):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def bg(h):
    r, g, b = rgb(h)
    return f"\x1b[48;2;{r};{g};{b}m"


def fg(h):
    r, g, b = rgb(h)
    return f"\x1b[38;2;{r};{g};{b}m"


def ink(h):
    r, g, b = rgb(h)
    return "#000000" if 0.299 * r + 0.587 * g + 0.114 * b > 140 else "#FFFFFF"


def which():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg in ("dark", "light", "both"):
        return arg
    mode = HOME / ".config" / "theme.mode"
    m = mode.read_text().strip() if mode.exists() else "dark"
    return "light" if m == "light" else "dark"


def section(variant):
    idn, ansi = SPEC[variant]["identity"], SPEC[variant]["ansi"]
    label = SPEC["meta"]["dark" if variant == "dark" else "light"]
    grey = fg(idn["grey"])

    print()
    print(
        f"  {bg(idn['orange'])}{fg(idn['bg'])} {label} {R} "
        f"{fg(idn['orange'])}{variant}{R}  {grey}16 ANSI slots{R}"
    )
    print()

    def cell(i):
        h = ansi[f"color{i}"]
        sw = f"{bg(h)}{fg(ink(h))}  {i:>2}  {R}"
        return f"{sw} {fg(h)}{SLOTS[i]:<10}{R} {grey}{h}{R}"

    for i in range(8):
        print("  " + cell(i) + "    " + cell(i + 8))

    print()
    names = ["orange", "magenta", "cyan", "green", "yellow", "red", "blue", "grey"]
    strip = "  ".join(f"{bg(idn[n])}{fg(ink(idn[n]))} {n} {R}" for n in names)
    print("  " + strip)
    print(f"  {grey}bg {idn['bg']}   fg {idn['fg']}{R}")
    print()


def main():
    w = which()
    for v in ["dark", "light"] if w == "both" else [w]:
        section(v)


if __name__ == "__main__":
    main()
