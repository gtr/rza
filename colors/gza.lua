-- File: gza.lua
-- Author: Gerardo Torres Castro
-- Description: Light counterpart to rza. Crisp white bg, black text,
--              amber/magenta accents. Mirrors rza.lua group-for-group.

---@diagnostic disable: undefined-global

if vim.g.colors_name then
  vim.cmd("hi clear")
end
vim.o.termguicolors = true
vim.o.background = "light"
vim.g.colors_name = "gza"

-- theme palette (light)
local theme = {
  bg = "#FFFFFF",
  fg = "#000000",
  faint = "#C8C8C8", -- indent guides / end-of-buffer (was dark_grey)
  grey = "#6E6E6E", -- comments, borders (was grey)
  amber = "#B26A00", -- was orange
  magenta = "#A00060", -- was magenta
  teal = "#0B7285", -- was cyan
  green = "#1B7A2E", -- was green
  gold = "#7A5C00", -- was yellow
  red = "#C1121F", -- was red
  blue = "#0000CD", -- was blue
  sel = "#FFD27A", -- visual/selection highlight (light amber)
  todobg = "#FFE066", -- todo highlight
}

local set = function(name, spec)
  vim.api.nvim_set_hl(0, name, spec)
end

-- Core
set("Normal", { fg = theme.fg, bg = theme.bg })
set("Comment", { fg = theme.grey, italic = true })
set("Constant", { fg = theme.green })
set("Identifier", { fg = theme.teal })
set("Ignore", { fg = theme.bg })
set("Search", { fg = "#FFFFFF", bg = theme.blue })
set("Special", { fg = theme.magenta })
set("Statement", { fg = theme.gold })
set("Error", { fg = "#FFFFFF", bg = theme.red })
set("Todo", { fg = theme.fg, bg = theme.todobg })
set("Directory", { fg = theme.magenta, bold = true })
set("ErrorMsg", { fg = "#FFFFFF", bg = theme.red })
set("IncSearch", { reverse = true })
set("LineNr", { fg = theme.amber })
set("CursorLineNr", { fg = "#FFFFFF", bg = theme.blue, bold = true })
set("MoreMsg", { fg = theme.red })
set("NonText", { fg = theme.grey })
set("Question", { fg = theme.teal, bold = true })
set("SpecialKey", { fg = theme.teal, bold = true })
set("String", { fg = theme.green })
set("WarningMsg", { fg = theme.red })
set("Variable", { fg = theme.fg })
set("Visual", { fg = theme.fg, bg = theme.sel })
set("Function", { fg = theme.teal })

-- Tree-sitter groups
set("@type", { fg = theme.amber })
set("@keyword", { fg = theme.magenta })
set("@keyword.type", { fg = theme.magenta })
set("@lsp.type.keyword", { fg = theme.magenta })
set("@number", { fg = theme.green })
set("@variable.builtin", { fg = theme.magenta })
set("@variable", { fg = theme.fg })
set("@module", { fg = theme.fg })
set("@punctuation.delimiter", { fg = theme.magenta })
set("@punctuation.bracket", { fg = theme.grey })
set("@punctuation.bracket.rust", { fg = theme.grey })
set("@operator", { fg = theme.magenta })

-- Borders / Separators
set("WinSeparator", { fg = theme.grey })
set("EndOfBuffer", { fg = theme.faint })
set("IblIndent", { fg = theme.faint })
set("IblScope", { fg = theme.grey })
set("WinFill", { fg = theme.grey, bg = "NONE" })
set("WinBar", { fg = theme.grey, bg = "NONE" })
set("WinBarNC", { fg = theme.grey, bg = "NONE" })

-- Status line
set("StatusLine", { fg = theme.fg, bg = "#EDEDED" })
set("StatusLineNC", { fg = theme.grey, bg = theme.bg })

-- Markdown
set("@markup.heading", { fg = theme.magenta })
set("@markup.strong", { fg = theme.green, bold = true })
set("@markup.italic", { fg = theme.gold, italic = true })
set("@markup.raw.markdown_inline", { fg = theme.amber })
set("@markup.quote.markdown", { fg = theme.grey })
set("@markup.raw.block", { fg = theme.amber })

-- Alpha
set("AlphaHeader", { fg = theme.magenta, bold = true })
set("AlphaButtons", { fg = theme.magenta, bold = true })
set("AlphaFooter", { fg = theme.magenta, bold = true })

-- Git
set("GitSignsAdd", { fg = theme.green })
set("GitSignsChange", { fg = theme.amber })
set("GitSignsDelete", { fg = theme.red })
set("SignAdd", { fg = theme.green })
set("SignChange", { fg = theme.amber })
set("SignDelete", { fg = theme.red })

-- Floating windows (shared border color for fff, telescope, etc.)
set("FloatBorder", { fg = theme.fg })
-- Float background = real bg (oil, telescope, noice, etc. use NormalFloat;
-- without this, floats fall back to Neovim's default lavender light-float).
set("NormalFloat", { fg = theme.fg, bg = theme.bg })

-- Telescope
set("TelescopeBorder", { fg = theme.green })
set("TelescopePromptBorder", { fg = theme.green })
set("TelescopeResultsBorder", { fg = theme.green })
set("TelescopePreviewBorder", { fg = theme.green })

-- Diagnostics
set("DiagnosticVirtualTextWarn", { fg = theme.amber })
set("DiagnosticVirtualTextError", { fg = theme.red })
set("DiagnosticVirtualTextInfo", { fg = theme.teal })
set("DiagnosticVirtualTextHint", { fg = theme.green })

-- Noice diagnostic virtual text
set("NoiceVirtualText", { fg = theme.amber })
set("NoiceVirtualTextError", { fg = theme.red })
set("NoiceVirtualTextWarn", { fg = theme.amber })
set("NoiceVirtualTextInfo", { fg = theme.teal })
set("NoiceVirtualTextHint", { fg = theme.green })

set("NotifyERRORIcon", { fg = theme.red })
set("NotifyERRORTitle", { fg = theme.red })
set("NotifyERRORBorder", { fg = theme.red })
set("NotifyERRORBody", { fg = theme.fg })

set("NotifyWARNIcon", { fg = theme.amber })
set("NotifyWARNTitle", { fg = theme.amber })
set("NotifyWARNBorder", { fg = theme.amber })
set("NotifyWARNBody", { fg = theme.fg })

-- Oil
set("OilFile", { fg = theme.green })
set("OilBackground", { bg = theme.bg })
