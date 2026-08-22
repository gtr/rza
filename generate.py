#!/usr/bin/env python3

"""
Generate tool configs from palette.toml (kitty, fish, starship, k9s)
Usage: `python3 generate.py`
"""

import tomllib
import pathlib
import sys
import difflib

HERE = pathlib.Path(__file__).resolve().parent
HOME = pathlib.Path.home()
SPEC = tomllib.loads((HERE / "palette.toml").read_text())
ROLES = SPEC["roles"]
DRY = "--dry-run" in sys.argv
VARIANTS = {"dark": ("rza", "dark.conf"), "light": ("gza", "light.conf")}
HEADER = "# GENERATED from palette.toml — do not edit by hand. `python3 ~/gtr/rza/generate.py`"


def hex_of(variant, name):
    return SPEC[variant]["identity"][name]


def role(variant, r):
    return hex_of(variant, ROLES[r])


def kitty_conf(variant):
    idn, ui, ansi = (
        SPEC[variant]["identity"],
        SPEC[variant]["ui"],
        SPEC[variant]["ansi"],
    )
    out = [
        f"{HEADER}  (variant: {variant})",
        f"foreground           {idn['fg']}",
        f"background           {idn['bg']}",
        f"cursor               {ui['cursor']}",
        f"cursor_text_color    {ui['cursor_text']}",
        f"selection_foreground {ui['selection_fg']}",
        f"selection_background {ui['selection_bg']}",
        "",
    ]
    out += [f"color{i:<2} {ansi[f'color{i}']}" for i in range(16)]
    return "\n".join(out) + "\n"


def fish_theme(variant):
    idn, ui = SPEC[variant]["identity"], SPEC[variant]["ui"]
    b = lambda h: h.lstrip("#")
    r = lambda x: b(role(variant, x))
    out = [
        f"# name: '{VARIANTS[variant][0]}'",
        HEADER,
        "fish_color_normal normal",
        f"fish_color_command {r('func')}",
        f"fish_color_keyword {r('keyword')}",
        f"fish_color_end {r('keyword')}",
        f"fish_color_comment {r('comment')}",
        f"fish_color_error {r('error')} --bold",
        f"fish_color_escape {r('escape')}",
        f"fish_color_operator {r('operator')}",
        f"fish_color_redirection {r('operator')}",
        f"fish_color_option {r('accent')}",
        f"fish_color_param {b(idn['fg'])}",
        f"fish_color_quote {r('string')}",
        f"fish_color_autosuggestion {b(idn['dim'])}",
        f"fish_color_cwd {r('added')}",
        f"fish_color_cwd_root {r('error')}",
        "fish_color_host normal",
        f"fish_color_host_remote {r('accent')}",
        f"fish_color_status {r('error')}",
        f"fish_color_user {r('added')}",
        "fish_color_valid_path --underline",
        "fish_color_cancel --reverse",
        "fish_color_history_current --bold",
        f"fish_color_search_match {b(ui['selection_fg'])} --background={b(ui['selection_bg'])}",
        f"fish_color_selection {b(idn['fg'])} --bold --background={b(idn['faint'])}",
        f"fish_pager_color_progress {r('comment')}",
        f"fish_pager_color_description {r('comment')}",
        f"fish_pager_color_prefix {r('func')} --bold",
        "fish_pager_color_completion normal",
        f"fish_pager_color_selected_background --background={b(idn['faint'])}",
    ]
    return "\n".join(out) + "\n"


def replace_managed(text, block_id, inner):
    lines = text.splitlines()
    si = next(
        (
            i
            for i, l in enumerate(lines)
            if l.startswith("# >>> rza:generated") and block_id in l
        ),
        None,
    )
    if si is None:
        return None
    ei = next(
        (
            i
            for i in range(si + 1, len(lines))
            if lines[i].strip().startswith("# <<< rza:generated")
        ),
        None,
    )
    if ei is None:
        return None
    new = lines[: si + 1] + inner.splitlines() + lines[ei:]
    return "\n".join(new) + ("\n" if text.endswith("\n") else "")


def starship_content(path):
    if not path.exists():
        return None

    def pal(variant):
        r = lambda x: role(variant, x)
        return "\n".join(
            [
                f"[palettes.{VARIANTS[variant][0]}]",
                f'user      = "{r("accent")}"',
                f'cwd       = "{r("directory")}"',
                f'git       = "{r("added")}"',
                f'branch    = "{r("added")}"',
                f'lang      = "{r("keyword")}"',
                f'prompt    = "{hex_of(variant, "fg")}"',
                f'error     = "{r("error")}"',
                f'dim       = "{hex_of(variant, "grey")}"',
            ]
        )

    return replace_managed(
        path.read_text(), "palettes", pal("dark") + "\n" + pal("light")
    )


def k9s_skin():
    a = SPEC["adaptive"]
    q = lambda k: f'"{a[k]}"'
    return f"""{HEADER}
# Terminal-adaptive: bg/fg use "default", so k9s follows the terminal (kitty).
k9s:
  body: {{fgColor: default, bgColor: default, logoColor: {q("accent")}, logoColorMsg: default}}
  prompt: {{fgColor: default, bgColor: default, suggestColor: {q("accent")}}}
  info: {{fgColor: {q("accent")}, sectionColor: default}}
  dialog:
    fgColor: default
    bgColor: default
    buttonFgColor: {q("fg_on_accent")}
    buttonBgColor: {q("accent")}
    buttonFocusFgColor: {q("fg_on_accent")}
    buttonFocusBgColor: {q("selection")}
    labelFgColor: {q("accent")}
    fieldFgColor: default
  frame:
    border: {{fgColor: {q("grey")}, focusColor: {q("accent")}}}
    menu: {{fgColor: default, keyColor: {q("accent")}, numKeyColor: {q("accent")}}}
    crumbs: {{fgColor: {q("fg_on_accent")}, bgColor: {q("accent")}, activeColor: {q("selection")}}}
    status:
      newColor: {q("info")}
      modifyColor: {q("accent")}
      addColor: {q("ok")}
      errorColor: {q("error")}
      highlightColor: {q("accent")}
      killColor: {q("special")}
      completedColor: {q("grey")}
    title:
      fgColor: {q("accent")}
      bgColor: default
      highlightColor: {q("accent")}
      counterColor: {q("info")}
      filterColor: {q("ok")}
  views:
    charts: {{bgColor: default, defaultDialColors: [{q("ok")}, {q("error")}], defaultChartColors: [{q("ok")}, {q("error")}]}}
    table:
      fgColor: default
      bgColor: default
      cursorFgColor: {q("fg_on_accent")}
      cursorBgColor: {q("selection")}
      header: {{fgColor: {q("accent")}, bgColor: default, sorterColor: {q("info")}}}
    xray: {{fgColor: default, bgColor: default, cursorColor: {q("selection")}, graphicColor: {q("accent")}, showIcons: false}}
    yaml: {{keyColor: {q("accent")}, colonColor: {q("grey")}, valueColor: default}}
    logs: {{fgColor: default, bgColor: default, indicator: {{fgColor: {q("accent")}, bgColor: default}}}}
"""


def targets():
    for variant, (theme, kitty_file) in VARIANTS.items():
        yield HOME / ".config" / "kitty" / kitty_file, kitty_conf(variant)
        yield (
            HOME / ".config" / "fish" / "themes" / f"{theme}.theme",
            fish_theme(variant),
        )
    ss = HOME / ".config" / "starship.toml"
    yield ss, starship_content(ss)
    yield (
        HOME / "Library" / "Application Support" / "k9s" / "skins" / "gtr.yaml",
        k9s_skin(),
    )


def main():
    changed = 0
    for path, content in targets():
        rel = str(path).replace(str(HOME), "~")
        if content is None:
            print(f"  !  {rel}  (skipped — managed markers not found)")
            continue
        old = path.read_text() if path.exists() else ""
        if old == content:
            print(f"  =  {rel}")
            continue
        changed += 1
        print(f"  {'~' if DRY else '✎'}  {rel}")
        if DRY:
            for line in difflib.unified_diff(
                old.splitlines(), content.splitlines(), lineterm="", n=1
            ):
                print("      " + line)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    print(f"\n{changed} file(s) {'would change' if DRY else 'written'}.")
    if not DRY and changed:
        print("Reload kitty (ctrl+cmd+,) and open a new fish shell to see it.")


if __name__ == "__main__":
    main()
