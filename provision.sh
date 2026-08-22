#!/usr/bin/env bash
set -uo pipefail
HOST="${1:?usage: provision.sh <ssh-host>}"
export PATH="/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:${PATH}"
say() { printf '\033[38;2;255;198;54m==>\033[0m %s\n' "$1"; }

say "theme repos"
rsync -az --delete "$HOME/gtr/rza/" "$HOST:gtr/rza/"
rsync -az --delete "$HOME/gtr/gza/" "$HOST:gtr/gza/"

say "nvim theme-watcher"
ssh "$HOST" 'mkdir -p ~/.config/nvim/lua/main'
rsync -az "$HOME/.config/nvim/lua/main/theme.lua" "$HOST:.config/nvim/lua/main/theme.lua"

say "fish themes"
ssh "$HOST" 'mkdir -p ~/.config/fish/themes'
rsync -az "$HOME/.config/fish/themes/rza.theme" "$HOME/.config/fish/themes/gza.theme" "$HOST:.config/fish/themes/"

say "rust treesitter parser"
ssh "$HOST" 'command -v nvim >/dev/null 2>&1 && nvim --headless -c "lua pcall(function() require(\"nvim-treesitter\").install({\"rust\"}) end)" -c "sleep 40" -c "qa!" >/dev/null 2>&1 || true'

say "theme.mode + toggle sync"
ssh "$HOST" 'printf dark > ~/.config/theme.mode'
touch "$HOME/.config/theme/remotes"
grep -qxF "$HOST" "$HOME/.config/theme/remotes" || echo "$HOST" >> "$HOME/.config/theme/remotes"

echo "Done! Fresh nvim configs also need init.lua: a gza plugin entry + require('main.theme').setup()"
