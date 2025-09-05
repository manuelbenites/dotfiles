return {
  "stevearc/conform.nvim",
  config = function()
    require("conform").setup({
      formatters = {
        lua = { "stylua" },
        javascript = { "prettierd", "prettier", stop_after_first = true },
      },
      format_after_save = {
        lsp_fallback = true,
        async = true,
        timeout_ms = 500,
      }
    });
  end,
}
