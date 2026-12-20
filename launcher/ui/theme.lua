local Theme = {
    background = { 0.055, 0.070, 0.090, 1 },
    panel = { 0.090, 0.115, 0.140, 1 },
    panel_alt = { 0.115, 0.145, 0.170, 1 },
    accent = { 0.30, 0.86, 0.55, 1 },
    accent_alt = { 0.27, 0.72, 0.90, 1 },
    text = { 0.92, 0.95, 0.97, 1 },
    muted = { 0.58, 0.65, 0.70, 1 },
    warning = { 1.00, 0.73, 0.30, 1 },
    danger = { 1.00, 0.38, 0.38, 1 },
}

function Theme.set(name)
    if name == "classic" then
        Theme.accent = { 0.35, 0.82, 0.32, 1 }
        Theme.accent_alt = { 0.55, 0.70, 0.35, 1 }
    elseif name == "neon" then
        Theme.accent = { 0.15, 0.95, 0.88, 1 }
        Theme.accent_alt = { 0.58, 0.42, 1.00, 1 }
    else
        Theme.accent = { 0.30, 0.86, 0.55, 1 }
        Theme.accent_alt = { 0.27, 0.72, 0.90, 1 }
    end
end

return Theme
