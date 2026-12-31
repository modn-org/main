local fs = mods_host.fs
local dir = mods_host.directory

local policy = {
    game_id = "valheim",
    api_version = mods_host.api_version,
    version = "0.1.0",
    marker = "valheim.exe",
}

local LOADER_LIBRARY = "BepInEx/core/BepInEx.Preloader.dll"
local LOADER_PROXY = "winhttp.dll"
local LOADER_WRAPPER = "BepInExPack_Valheim/"

-- Thunderstore mod managers place a package file by the first folder in its
-- path that has one of these names. The part after that folder is kept.
-- https://github.com/ebkr/r2modmanPlus/wiki/Structuring-your-Thunderstore-package
local MOD_FOLDERS = {
    plugins = { name = "plugins", kind = "bepinex-plugin" },
    patchers = { name = "patchers", kind = "bepinex-patcher" },
    core = { name = "core", kind = "bepinex-core" },
    monomod = { name = "monomod", kind = "bepinex-monomod" },
    slimvml = { name = "SlimVML", kind = "slimvml-plugin" },
}

local SHARED_LIBRARIES = {
    ["0harmony"] = true,
    ["newtonsoft.json"] = true,
    ["yamldotnet"] = true,
    ["serversync"] = true,
}

local function metadata(root_id, relative)
    local ok, value = pcall(fs.metadata, root_id, relative)
    if ok then return value end
    return nil
end

local function present(relative, kind)
    local item = metadata(1, relative)
    return item ~= nil and item.kind == kind
end

function policy.validate()
    return present(policy.marker, "file")
end

local lower = string.lower

local function basename(path)
    return string.match(path, "[^/]+$")
end

local function extension(path)
    return string.match(lower(path), "%.([^%./]+)$") or ""
end

local function split_path(path)
    local parts = {}
    for part in string.gmatch(path, "[^/]+") do table.insert(parts, part) end
    return parts
end

local function starts_with(value, prefix)
    return string.sub(value, 1, #prefix) == prefix
end

local DOCUMENTS = { readme = true, changelog = true, license = true, licence = true }

local function is_package_document(path)
    if string.find(path, "/", 1, true) then return false end
    local name = lower(path)
    local stem = string.match(name, "^(.*)%.txt$") or name
    return name == "manifest.json" or name == "icon.png" or extension(name) == "md"
        or DOCUMENTS[stem] == true
end

local function result(operations, blockers)
    return { schema_version = 1, operations = operations, blockers = blockers }
end

local function loader_root(files)
    local found = {}
    for _, file in ipairs(files) do found[file.source] = true end
    for _, prefix in ipairs({ LOADER_WRAPPER, "" }) do
        if found[prefix .. LOADER_LIBRARY] then return prefix end
    end
    return nil
end

local function plan_loader(files, prefix)
    local operations, blockers = {}, {}
    local root = string.match(prefix, "^(.*)/$") or ""
    for _, file in ipairs(files) do
        local inside = starts_with(file.source, prefix)
        local path = inside and string.sub(file.source, #prefix + 1) or file.source
        local name = lower(path)
        local kind
        if inside and (starts_with(path, "BepInEx/core/") or starts_with(path, "BepInEx/config/")) then
            kind = "bepinex-loader"
        elseif inside and name == LOADER_PROXY then
            kind = "native-library"
        elseif inside and (name == "doorstop_config.ini" or name == ".doorstop_version") then
            kind = "bepinex-loader"
        end
        if kind then
            table.insert(operations, {
                source = file.source, destination = path, kind = kind, package_root = root,
            })
        elseif not is_package_document(path)
            and not (inside and (extension(name) == "sh" or starts_with(name, "doorstop_libs/"))) then
            table.insert(blockers, {
                code = "UNRECOGNIZED_LAYOUT",
                message = "The BepInEx package holds an unknown file: " .. file.source,
            })
        end
    end
    return result(operations, blockers)
end

local function place(source)
    local parts = split_path(source)
    for index = 1, #parts - 1 do
        local folder = lower(parts[index])
        local rest = table.concat(parts, "/", index + 1)
        if folder == "config" then
            return { folder = "config", kind = "bepinex-config", rest = rest }
        elseif MOD_FOLDERS[folder] then
            local target = MOD_FOLDERS[folder]
            return { folder = target.name, kind = target.kind, rest = rest }
        end
    end
    local name = parts[#parts]
    local folder = string.sub(lower(name), -7) == ".mm.dll" and "monomod" or "plugins"
    return { folder = folder, kind = MOD_FOLDERS[folder].kind, rest = name }
end

local function hash_name(files)
    local hash = 2166136261
    for _, file in ipairs(files) do
        for index = 1, #file.source do
            hash = (hash * 31 + string.byte(file.source, index)) % 4294967296
        end
        hash = (hash * 31 + 10) % 4294967296
    end
    return string.format("mod-%08x", hash)
end

local function safe_name(stem)
    local name = string.gsub(stem, "[^A-Za-z0-9._ -]", "_")
    name = string.gsub(name, "^[. ]+", "")
    name = string.gsub(name, "[. ]+$", "")
    return name
end

-- A mod can bundle the library of another mod. All library names make the
-- folder name, so the bundled copy does not replace the one of the other mod.
local MAX_NAMES = 3

local function mod_folder(files, placed)
    local libraries, known = {}, {}
    for index, item in ipairs(placed) do
        if item.folder ~= "config" and extension(item.rest) == "dll" then
            local stem = string.sub(basename(item.rest), 1, -5)
            local name = safe_name(stem)
            if string.find(name, "%w") then
                local _, depth = string.gsub(item.rest, "/", "")
                local group = (SHARED_LIBRARIES[lower(stem)] and "1" or "0")
                    .. (item.folder == "plugins" and "0" or "1")
                local order = string.format("%s%03d%s%06d", group, depth, lower(name), index)
                table.insert(libraries, { order = order, group = group, name = name })
            end
        end
    end
    if #libraries == 0 then return hash_name(files) end
    table.sort(libraries, function(a, b) return a.order < b.order end)
    local names, more = {}, 0
    for _, library in ipairs(libraries) do
        if library.group == libraries[1].group and not known[lower(library.name)] then
            known[lower(library.name)] = true
            if #names < MAX_NAMES then
                table.insert(names, library.name)
            else
                more = more + 1
            end
        end
    end
    if more > 0 then table.insert(names, tostring(more)) end
    return table.concat(names, "+")
end

local function plan_mod(files)
    local operations, blockers = {}, {}
    local chosen, placed = {}, {}
    for _, file in ipairs(files) do
        if not is_package_document(file.source) then
            local parts = split_path(file.source)
            local game_file = false
            for index = 1, #parts - 1 do
                local part = lower(parts[index])
                if part == "valheim_data" or part == "unstripped_corlib" then game_file = true end
            end
            if game_file then
                table.insert(blockers, {
                    code = "GAME_FILE_PAYLOAD",
                    message = "The package replaces a file of the game: " .. file.source,
                })
            else
                table.insert(chosen, file)
                table.insert(placed, place(file.source))
            end
        end
    end
    local name = #placed > 0 and mod_folder(chosen, placed)
    for index, item in ipairs(placed) do
        local base = "BepInEx/" .. item.folder
        if item.folder ~= "config" then base = base .. "/" .. name end
        table.insert(operations, {
            source = chosen[index].source, destination = base .. "/" .. item.rest,
            kind = item.kind, package_root = "",
        })
    end
    return result(operations, blockers)
end

function policy.plan(files)
    local prefix = loader_root(files)
    if prefix then return plan_loader(files, prefix) end
    return plan_mod(files)
end

function policy.scan(limit)
    local mods, signals, issues = {}, {}, {}
    local incomplete = false

    local function issue(code)
        issues[code] = true
        incomplete = true
    end

    for _, signal in ipairs({
        { name = "BepInEx", relative_path = LOADER_LIBRARY, kind = "file" },
        { name = "Doorstop", relative_path = LOADER_PROXY, kind = "file" },
    }) do
        if present(signal.relative_path, "file") then table.insert(signals, signal) end
    end

    for _, folder in ipairs({ "plugins", "patchers", "core", "monomod", "slimvml" }) do
        local target = MOD_FOLDERS[folder]
        local base = "BepInEx/" .. target.name
        if present(base, "directory") then
            local ok, response = pcall(dir.list, 1, base, math.max(limit - #mods, 1))
            if not ok then
                issue("SCAN_UNREADABLE_ENTRY")
            else
                if response.incomplete then
                    local named = false
                    for _ in ipairs(response.unsafe_names or {}) do
                        issue("SCAN_UNSAFE_ENTRY")
                        named = true
                    end
                    if response.unreadable then issue("SCAN_UNREADABLE_ENTRY") named = true end
                    if response.truncated or not named then issue("SCAN_INCOMPLETE") end
                end
                for _, entry in ipairs(response.items) do
                    if entry.kind == "directory" or (entry.kind == "file"
                        and folder ~= "core" and extension(entry.name) == "dll") then
                        if #mods >= limit then
                            issue("SCAN_INCOMPLETE")
                            break
                        end
                        table.insert(mods, {
                            relative_path = base .. "/" .. entry.name, kind = target.kind,
                        })
                    end
                end
            end
        end
    end

    local scan_issues = {}
    for code in pairs(issues) do table.insert(scan_issues, code) end
    table.sort(scan_issues)
    table.sort(mods, function(a, b) return a.relative_path < b.relative_path end)
    return {
        mods = mods, framework_signals = signals, incomplete = incomplete,
        scan_issues = scan_issues, redmod_available = false,
    }
end

local SCAN_FINDINGS = {
    SCAN_INCOMPLETE = "The list of mods is not complete, because the scan reached its limit.",
    SCAN_UNSAFE_ENTRY = "Unsafe or linked entries were skipped.",
    SCAN_UNREADABLE_ENTRY = "Unreadable entries were skipped.",
}

function policy.doctor(report)
    local findings = {}
    local function add(code, severity, message, action)
        table.insert(findings, {
            code = code, severity = severity, message = message, action = action,
        })
    end

    local found = {}
    for _, signal in ipairs(report.framework_signals or {}) do
        found[signal.relative_path] = true
    end
    if found[LOADER_LIBRARY] and found[LOADER_PROXY] then
        add("BEPINEX_PRESENT", "info", "The mod loader BepInEx is installed.")
    elseif found[LOADER_LIBRARY] or found[LOADER_PROXY] then
        add("BEPINEX_INCOMPLETE", "warning",
            "The mod loader BepInEx is not complete, so mods do not load.",
            "Install BepInExPack Valheim again, then run `modn doctor`.")
    else
        add("BEPINEX_MISSING", "warning",
            "The mod loader BepInEx is not installed, so mods do not load.",
            "Install BepInExPack Valheim, then run `modn doctor`.")
    end

    for _, code in ipairs(report.scan_issues or {}) do
        if SCAN_FINDINGS[code] then add(code, "warning", SCAN_FINDINGS[code]) end
    end
    if report.incomplete and #(report.scan_issues or {}) == 0 then
        add("SCAN_INCOMPLETE", "warning", SCAN_FINDINGS.SCAN_INCOMPLETE)
    end

    for _, item in ipairs(report.mods or {}) do
        if not item.managed then
            add("UNMANAGED_CONTENT", "warning",
                "Modn did not install some of the mods in the BepInEx folder and does not change them.",
                "Look at the listed paths and remove them as their author describes, if you do not want them.")
            break
        end
    end

    local restore = "Install the mod again or uninstall it, then run `modn doctor`."
    local actions = {
        missing = restore,
        modified = restore,
        unsafe = "Inspect the game folder and resolve the unsafe path, then run `modn doctor`.",
        unreadable = "Restore access to the game folder, then run `modn doctor`.",
    }
    for _, status in ipairs({ "missing", "modified", "unsafe", "unreadable" }) do
        local count = 0
        for _, file in ipairs(report.owned_files or {}) do
            if file.status == status then count = count + 1 end
        end
        if count > 0 then
            add("OWNED_FILE_" .. string.upper(status), "warning",
                string.format("%d installed file(s) are %s.", count, status), actions[status])
        end
    end
    return findings
end

return policy
