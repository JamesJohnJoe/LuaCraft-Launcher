-- Safe first-pass filename classifier.
-- This does NOT open JAR/ZIP archives or parse manifests yet.

local Scanner = {}

local function ends_with(value, suffix)
    return value:sub(-#suffix):lower() == suffix
end

function Scanner.classify(filename)
    if type(filename) ~= "string" then
        return { kind = "unknown", status = "invalid-name" }
    end

    if ends_with(filename, ".jar") then
        return {
            kind = "java-mod-or-library",
            status = "archive-inspection-required",
            note = "JAR detected. Loader metadata and dependencies are not inspected by this prototype.",
        }
    end

    if ends_with(filename, ".mcaddon") or ends_with(filename, ".mcpack") then
        return {
            kind = "bedrock-pack",
            status = "manifest-validation-required",
            note = "Bedrock package detected. Manifest and dependency validation are not implemented yet.",
        }
    end

    if ends_with(filename, ".mcworld") then
        return {
            kind = "bedrock-world",
            status = "import-validation-required",
            note = "Bedrock world package detected. World import is not implemented yet.",
        }
    end

    return { kind = "unknown", status = "unsupported-extension" }
end

return Scanner
