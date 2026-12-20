local Translations = {}

Translations.available = {
    "English",
    "Filipino",
    "Pirate",
    "Villager (easter egg)",
}

Translations.strings = {
    English = {
        subtitle = "One launcher. Two separate editions.",
        java = "JAVA EDITION",
        bedrock = "BEDROCK EDITION",
        version = "Version profiles",
        no_profiles = "No profiles yet. Version installation is planned.",
        status = "Prototype: game launching is not implemented.",
        language = "Language",
        theme = "Theme",
        classic = "Classic",
        modern = "Modern",
        neon = "Neon",
    },
    Filipino = {
        subtitle = "Isang launcher. Dalawang magkahiwalay na edition.",
        java = "JAVA EDITION",
        bedrock = "BEDROCK EDITION",
        version = "Mga version profile",
        no_profiles = "Wala pang profile. Nasa plano ang pag-install ng version.",
        status = "Prototype: hindi pa gumagana ang paglulunsad ng laro.",
        language = "Wika",
        theme = "Tema",
        classic = "Klasiko",
        modern = "Moderno",
        neon = "Neon",
    },
    Pirate = {
        subtitle = "One launcher, two separate seas, matey!",
        java = "JAVA EDITION, ARR!",
        bedrock = "BEDROCK EDITION, ARR!",
        version = "Treasure maps (profiles)",
        no_profiles = "No maps aboard yet, captain!",
        status = "Prototype waters: launching be not ready.",
        language = "Tongue",
        theme = "Ship paint",
        classic = "Old flag",
        modern = "New flag",
        neon = "Glowin' flag",
    },
    ["Villager (easter egg)"] = {
        subtitle = "Hrmm! Two editions. Hrrm!",
        java = "HRMM JAVA",
        bedrock = "HRMM BEDROCK",
        version = "Hrmm... profiles",
        no_profiles = "Hrrm! No profiles yet!",
        status = "Hrmm! Prototype only. No game launch yet!",
        language = "Hrmm language",
        theme = "Hrmm style",
        classic = "Hrmm",
        modern = "Hrrm",
        neon = "HMMMM!",
    },
}

function Translations.get(language, key)
    local selected = Translations.strings[language] or Translations.strings.English
    return selected[key] or Translations.strings.English[key] or key
end

return Translations
