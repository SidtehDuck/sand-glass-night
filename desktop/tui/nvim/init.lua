vim.cmd.colorscheme('sand-glass-night')
vim.o.number = true
vim.o.cursorline = true
vim.o.signcolumn = 'yes'
vim.o.showmode = false
vim.o.statusline = '  %t %m%=%{&filetype}   %l:%c   %p%%  '
vim.o.clipboard = 'unnamedplus'
vim.api.nvim_create_autocmd('FileType', { callback = function() pcall(vim.treesitter.start) end })
