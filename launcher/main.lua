local Theme = require("ui.theme")
local Catalog = require("core.catalog")
local Translations = require("core.translations")

local state = {
    edition = "java",
    language_index = 1,
    theme_index = 2,
    language_names = Translations.available,
    themes = { "classic", "modern", "neon" },
    buttons = {},
}

local function tr(key)
    local language = state.language_names[state.language_index]
    return Translations.get(language, key)
end

local function set_color(color)
    love.graphics.setColor(color[1], color[2], color[3], color[4] or 1)
end

local function add_button(id, x, y, w, h, label, action, active)
    state.buttons[#state.buttons + 1] = {
        id = id, x = x, y = y, w = w, h = h,
        label = label, action = action, active = active,
    }
end

local function draw_button(button)
    if button.active then
        set_color(Theme.accent)
    else
        set_color(Theme.panel_alt)
    end
    love.graphics.rectangle("fill", button.x, button.y, button.w, button.h, 9, 9)

    if button.active then
        set_color(Theme.background)
    else
        set_color(Theme.text)
    end
    love.graphics.printf(button.label, button.x + 8, button.y + (button.h - 18) / 2,
        button.w - 16, "center")
end

local function draw_card(x, y, w, h, title, body, accent)
    set_color(Theme.panel)
    love.graphics.rectangle("fill", x, y, w, h, 14, 14)
    set_color(accent or Theme.accent)
    love.graphics.rectangle("fill", x, y, 5, h, 3, 3)
    set_color(Theme.text)
    love.graphics.print(title, x + 22, y + 18)
    set_color(Theme.muted)
    love.graphics.printf(body, x + 22, y + 52, w - 44, "left")
end

function love.load()
    love.graphics.setDefaultFilter("linear", "linear")
    love.window.setTitle("LuaCraft Launcher")
end

function love.draw()
    state.buttons = {}
    local width, height = love.graphics.getDimensions()

    set_color(Theme.background)
    love.graphics.clear(Theme.background)

    set_color(Theme.text)
    love.graphics.setFont(love.graphics.newFont(28))
    love.graphics.print("LuaCraft Launcher", 34, 26)

    love.graphics.setFont(love.graphics.newFont(14))
    set_color(Theme.muted)
    love.graphics.print(tr("subtitle"), 36, 63)

    local tabs_y = 102
    add_button("java", 34, tabs_y, 190, 42, tr("java"), function()
        state.edition = "java"
    end, state.edition == "java")
    add_button("bedrock", 234, tabs_y, 190, 42, tr("bedrock"), function()
        state.edition = "bedrock"
    end, state.edition == "bedrock")

    for _, button in ipairs(state.buttons) do draw_button(button) end

    local current = Catalog[state.edition]
    local edition_title = current.edition
    draw_card(34, 166, width - 68, 142, edition_title,
        "Profiles and files are isolated from the other edition. Nothing is downloaded by this prototype.",
        state.edition == "java" and Theme.accent or Theme.accent_alt)

    local profiles = current.profiles
    local body = #profiles == 0 and tr("no_profiles") or (#profiles .. " profile(s) configured.")
    draw_card(34, 326, width - 68, 112, tr("version"), body)

    draw_card(34, 456, width - 68, 88, "Status", tr("status"), Theme.warning)

    local bottom_y = height - 64
    love.graphics.setFont(love.graphics.newFont(13))
    add_button("language", 34, bottom_y, 260, 38,
        tr("language") .. ": " .. state.language_names[state.language_index],
        function()
            state.language_index = state.language_index % #state.language_names + 1
        end, false)
    add_button("theme", 306, bottom_y, 220, 38,
        tr("theme") .. ": " .. tr(state.themes[state.theme_index]),
        function()
            state.theme_index = state.theme_index % #state.themes + 1
            Theme.set(state.themes[state.theme_index])
        end, false)
    for i = #state.buttons - 1, #state.buttons do
        draw_button(state.buttons[i])
    end
end

function love.mousepressed(x, y, button)
    if button ~= 1 then return end
    for _, item in ipairs(state.buttons) do
        if x >= item.x and x <= item.x + item.w and
            y >= item.y and y <= item.y + item.h then
            item.action()
            return
        end
    end
end
