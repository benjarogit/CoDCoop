#pragma once

#include <windows.h>
#include <algorithm>
#include <cwctype>
#include <string>
#include <vector>
#include "suite_check.h"

namespace setup_discovery {
constexpr int COD1 = 1, UO = 2, COD2 = 4;
enum class Source { Anker, Steam, Registry, Nearby, Manual };
struct Candidate {
    std::wstring path;
    Source source;
    int games;
};
constexpr size_t MAX_CONFIG_BYTES = 1024 * 1024;
constexpr size_t MAX_CANDIDATES = 32;
constexpr unsigned MAX_LIBRARY_ENTRIES = 256;

inline bool Directory(const std::wstring& path)
{
    const DWORD attrs = GetFileAttributesW(path.c_str());
    return attrs != INVALID_FILE_ATTRIBUTES && (attrs & FILE_ATTRIBUTE_DIRECTORY);
}

inline std::wstring AbsolutePath(std::wstring path)
{
    // Do not probe relative paths, device paths or UNC paths found in a library file.
    std::replace(path.begin(), path.end(), L'/', L'\\');
    if (path.size() < 3 || !iswalpha(path[0]) || path[1] != L':' || path[2] != L'\\') return {};
    wchar_t full[MAX_PATH]{};
    const DWORD length = GetFullPathNameW(path.c_str(), MAX_PATH, full, nullptr);
    if (!length || length >= MAX_PATH) return {};
    path.assign(full, length);
    while (path.size() > 3 && path.back() == L'\\') path.pop_back();
    const UINT drive = GetDriveTypeW(path.substr(0, 3).c_str());
    return drive == DRIVE_FIXED || drive == DRIVE_REMOVABLE || drive == DRIVE_RAMDISK || drive == DRIVE_CDROM
        ? path : std::wstring{};
}

inline std::wstring Utf8Path(const std::string& text)
{
    if (text.empty() || text.find('\0') != std::string::npos) return {};
    const int size = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, text.data(), (int)text.size(), nullptr, 0);
    if (!size || size >= MAX_PATH) return {};
    std::wstring path(size, L'\0');
    MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, text.data(), (int)text.size(), path.data(), size);
    return AbsolutePath(path);
}

inline bool GameExecutable(const std::wstring& path)
{
    DWORD type = 0;
    return GetBinaryTypeW(path.c_str(), &type) && type == SCS_32BIT_BINARY;
}

inline bool GameArchive(const std::wstring& path)
{
    HANDLE file = CreateFileW(path.c_str(), GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, 0, nullptr);
    if (file == INVALID_HANDLE_VALUE) return false;
    unsigned char magic[4]{};
    LARGE_INTEGER size{};
    DWORD read{};
    const bool present = GetFileSizeEx(file, &size) && size.QuadPart > 22 &&
        ReadFile(file, magic, sizeof magic, &read, nullptr) && read == sizeof magic &&
        magic[0] == 'P' && magic[1] == 'K' && magic[2] == 3 && magic[3] == 4;
    CloseHandle(file);
    return present;
}

inline int GamesIn(const std::wstring& path)
{
    const bool cod1 = GameExecutable(path + L"\\CoDSP.exe") && GameArchive(path + L"\\Main\\pak0.pk3");
    int games = cod1 ? COD1 : 0;
    if (cod1 && GameExecutable(path + L"\\CoDUOSP.exe") && GameArchive(path + L"\\uo\\pakuo00.pk3"))
        games |= UO;
#ifdef COOP_EXPERIMENTAL_COD2
    if (GameExecutable(path + L"\\CoD2SP_s.exe") && Directory(path + L"\\main")) games |= COD2;
#endif
    return games;
}

inline std::string ConfigFile(const std::wstring& path)
{
    const DWORD attrs = GetFileAttributesW(path.c_str());
    if (attrs == INVALID_FILE_ATTRIBUTES || (attrs & (FILE_ATTRIBUTE_DIRECTORY | FILE_ATTRIBUTE_REPARSE_POINT)))
        return {};
    HANDLE file = CreateFileW(path.c_str(), GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, nullptr, OPEN_EXISTING, 0, nullptr);
    if (file == INVALID_HANDLE_VALUE) return {};
    LARGE_INTEGER bytes{};
    std::string data;
    if (GetFileSizeEx(file, &bytes) && bytes.QuadPart > 0 && bytes.QuadPart <= MAX_CONFIG_BYTES) {
        data.resize((size_t)bytes.QuadPart);
        DWORD read{};
        if (!ReadFile(file, data.data(), (DWORD)data.size(), &read, nullptr) || read != data.size()) data.clear();
    }
    CloseHandle(file);
    return data;
}

inline Source PathSource(std::wstring path)
{
    for (auto& c : path) c = (wchar_t)towlower(c);
    if (path.find(L"\\steamapps\\common\\") != std::wstring::npos) return Source::Steam;
    if (path.find(L"\\ankergames\\") != std::wstring::npos || path.find(L"\\call of duty (2003)-") != std::wstring::npos)
        return Source::Anker;
    return Source::Manual;
}

inline bool Add(std::vector<Candidate>& found, const std::wstring& candidate, Source source, bool manual = false)
{
    auto path = AbsolutePath(candidate);
    if (path.empty()) return false;
    for (auto& entry : found) {
        if (_wcsicmp(entry.path.c_str(), path.c_str())) continue;
        if (source < entry.source) entry.source = source;
        return true;
    }
    if (!manual && found.size() >= MAX_CANDIDATES) return false;
    const int games = GamesIn(path);
    if (!games) return false;
    found.push_back({std::move(path), source, games});
    return true;
}

inline void AddAnkerRoot(std::vector<Candidate>& found, const std::wstring& candidate)
{
    auto root = AbsolutePath(candidate);
    if (root.empty() || found.size() >= MAX_CANDIDATES || !Directory(root)) return;
    Add(found, root, Source::Anker);
    for (const auto& library : {root, root + L"\\Games", root + L"\\AnkerGames\\Games"}) {
        Add(found, library + L"\\Call of Duty", Source::Anker);
        WIN32_FIND_DATAW entry{};
        const HANDLE search = FindFirstFileW((library + L"\\Call of Duty (2003)-*").c_str(), &entry);
        if (search == INVALID_HANDLE_VALUE) continue;
        unsigned inspected = 0;
        do {
            if (!(entry.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)) continue;
            const auto wrapper = library + L"\\" + entry.cFileName;
            Add(found, wrapper, Source::Anker);
            Add(found, wrapper + L"\\Call of Duty", Source::Anker);
        } while (++inspected < 32 && FindNextFileW(search, &entry));
        FindClose(search);
    }
}

inline void AddAnkerConfig(std::vector<Candidate>& found, const std::wstring& config)
{
    const auto library = suite::Json::parse(ConfigFile(config + L"\\library.json"), nullptr, false);
    if (library.is_object()) {
        const auto games = library.find("games");
        if (games != library.end() && (games->is_object() || games->is_array())) {
            unsigned inspected = 0;
            for (const auto& entry : *games) {
                if (++inspected > MAX_LIBRARY_ENTRIES) break;
                if (!entry.is_object()) continue;
                const auto root = entry.find("root");
                if (root != entry.end() && root->is_string())
                    AddAnkerRoot(found, Utf8Path(root->get<std::string>()));
            }
        }
    }
    const auto preferences = suite::Json::parse(ConfigFile(config + L"\\preferences.json"), nullptr, false);
    if (!preferences.is_object()) return;
    for (auto key : {"library_root", "downloads_root"}) {
        const auto path = preferences.find(key);
        if (path != preferences.end() && path->is_string()) AddAnkerRoot(found, Utf8Path(path->get<std::string>()));
    }
    const auto previous = preferences.find("earlier_downloads_roots");
    if (previous != preferences.end() && previous->is_array())
        for (size_t i = 0; i < std::min<size_t>(previous->size(), 16); ++i)
            if ((*previous)[i].is_string()) AddAnkerRoot(found, Utf8Path((*previous)[i].get<std::string>()));
}

// Steam libraryfolders.vdf uses quoted KeyValues strings. Read tokens without
// interpreting backslashes in disk paths as JSON escapes.
inline bool NextVdfString(const std::string& data, size_t& cursor, std::string& value)
{
    cursor = data.find('"', cursor);
    if (cursor == std::string::npos) return false;
    value.clear();
    while (++cursor < data.size()) {
        char c = data[cursor];
        if (c == '"') { ++cursor; return true; }
        if (c == '\\' && cursor + 1 < data.size() && (data[cursor + 1] == '\\' || data[cursor + 1] == '"'))
            c = data[++cursor];
        value += c;
    }
    return false;
}

inline void AddSteamLibrary(std::vector<Candidate>& found, const std::wstring& root)
{
    const auto steam = AbsolutePath(root);
    if (steam.empty()) return;
    Add(found, steam + L"\\steamapps\\common\\Call of Duty", Source::Steam);
#ifdef COOP_EXPERIMENTAL_COD2
    Add(found, steam + L"\\steamapps\\common\\Call of Duty 2", Source::Steam);
#endif
}

inline void AddSteam(std::vector<Candidate>& found, const std::wstring& candidate)
{
    const auto root = AbsolutePath(candidate);
    if (root.empty()) return;
    AddSteamLibrary(found, root);
    const auto data = ConfigFile(root + L"\\steamapps\\libraryfolders.vdf");
    unsigned inspected = 0;
    size_t cursor = 0;
    std::string token;
    while (inspected < 64 && NextVdfString(data, cursor, token)) {
        if (token != "path") continue;
        if (!NextVdfString(data, cursor, token)) break;
        AddSteamLibrary(found, Utf8Path(token));
        ++inspected;
    }
}
}
