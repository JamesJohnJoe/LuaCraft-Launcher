-- These are empty starter catalogues, not live game-version manifests.
-- Populate them only from authoritative metadata sources in a future module.

local Catalog = {}

Catalog.java = {
    edition = "Java Edition",
    profiles = {},
    loaders = {
        "Vanilla",
        "Forge",
        "Fabric",
        "NeoForge",
        "Quilt",
        "Legacy loaders (planned)",
    },
}

Catalog.bedrock = {
    edition = "Bedrock Edition",
    profiles = {},
    package_extensions = {
        ".mcaddon",
        ".mcpack",
        ".mcworld",
    },
}

function Catalog.list(edition)
    if edition == "java" then
        return Catalog.java.profiles
    elseif edition == "bedrock" then
        return Catalog.bedrock.profiles
    end

    return nil, "Unknown edition. Use 'java' or 'bedrock'."
end

function Catalog.add_profile(edition, profile)
    local target, err = Catalog.list(edition)
    if not target then
        return false, err
    end
    if type(profile) ~= "table" or type(profile.name) ~= "string" or profile.name == "" then
        return false, "Profile must have a non-empty name."
    end

    profile.edition = edition
    target[#target + 1] = profile
    return true
end

return Catalog
