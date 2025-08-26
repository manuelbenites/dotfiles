return {
  "nvim-treesitter/nvim-treesitter",
  build = ":TSUpdate",
  config = function()
    local configs = require("nvim-treesitter.configs")
    configs.setup({
      ensure_installed = { "lua", "html", "css", "javascript", "typescript", "tsx" },
      highlight = { enable = true },
      indent = { enable = true }
    })
  end
}

