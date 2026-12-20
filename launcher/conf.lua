function love.conf(t)
    t.identity = "luacraft-launcher"
    t.version = "11.4"
    t.console = true

    t.window.title = "LuaCraft Launcher"
    t.window.width = 1120
    t.window.height = 720
    t.window.minwidth = 760
    t.window.minheight = 520
    t.window.resizable = true
    t.window.vsync = 1
    t.window.msaa = 0
end
