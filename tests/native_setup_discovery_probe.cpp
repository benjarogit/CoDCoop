#include "../installer/setup_discovery.h"
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <stdexcept>

namespace fs = std::filesystem;
using namespace setup_discovery;

static void Require(bool condition, const char* error)
{
    if (!condition) throw std::runtime_error(error);
}

static void Write(const fs::path& file, const std::string& data)
{
    fs::create_directories(file.parent_path());
    std::ofstream stream(file, std::ios::binary);
    stream.write(data.data(), data.size());
    Require(bool(stream), "write test fixture");
}

static void InstallGameFixture(const fs::path& game, const fs::path& exe, bool uo)
{
    const std::string archive = std::string("PK\x03\x04") + std::string(32, '\0');
    Write(game / L"Main" / L"pak0.pk3", archive);
    fs::copy_file(exe, game / L"CoDSP.exe");
    if (uo) {
        Write(game / L"uo" / L"pakuo00.pk3", archive);
        fs::copy_file(exe, game / L"CoDUOSP.exe");
    }
}

static Candidate Find(const std::vector<Candidate>& found, const fs::path& path)
{
    for (const auto& entry : found)
        if (_wcsicmp(entry.path.c_str(), path.c_str()) == 0) return entry;
    throw std::runtime_error("expected game candidate was not detected");
}

int wmain()
{
    wchar_t temp[MAX_PATH]{}, exe[MAX_PATH]{};
    if (!GetTempPathW(MAX_PATH, temp) || !GetModuleFileNameW(nullptr, exe, MAX_PATH)) return 2;
    const auto base = fs::path(temp) / (L"codcoop-discovery-" + std::to_wstring(GetCurrentProcessId()));
    if (!fs::create_directory(base)) return 2;
    int result = 0;
    try {
        const auto downloads = base / L"Downloads";
        const auto anker = downloads / L"AnkerGames" / L"Games" / L"Call of Duty (2003)-3278" / L"Call of Duty";
        const auto custom = base / L"Benutzerbibliothek\u00e9" / L"Call of Duty";
        const auto preferencesLibrary = base / L"Weitere Bibliothek";
        const auto thirdAnker = preferencesLibrary / L"Games" / L"Call of Duty";
        const auto incomplete = base / L"Multiplayer only";
        const auto invalidMain = base / L"Invalid main";
        const auto steam = base / L"Steam";
        const auto customSteam = base / L"D\u00e9p\u00f4t Steam";
        const auto steamGame = customSteam / L"steamapps" / L"common" / L"Call of Duty";
        InstallGameFixture(anker, exe, true);
        InstallGameFixture(custom, exe, false);
        InstallGameFixture(thirdAnker, exe, false);
        InstallGameFixture(steamGame, exe, false);
        fs::create_directories(incomplete);
        fs::copy_file(exe, incomplete / L"CoDMP.exe");
        Write(invalidMain / L"Main" / L"pak0.pk3", "Plain text is not a game archive");
        fs::copy_file(exe, invalidMain / L"CoDSP.exe");

        const auto config = base / L"Anker config";
        suite::Json games = {{"games", {{"123", {{"root", custom.u8string()}}}}}};
        suite::Json prefs = {{"earlier_downloads_roots", {preferencesLibrary.u8string(), "relative\\folder"}}};
        Write(config / L"library.json", games.dump());
        Write(config / L"preferences.json", prefs.dump());
        const auto steamPath = suite::Json(customSteam.u8string()).dump();
        Write(steam / L"steamapps" / L"libraryfolders.vdf",
              "\"libraryfolders\" { \"1\" { \"path\" " + steamPath + " } \"2\" { \"path\" " + steamPath + " } }");

        std::vector<Candidate> found;
        AddAnkerRoot(found, downloads.wstring());
        AddAnkerConfig(found, config.wstring());
        AddSteam(found, steam.wstring());
        Require(found.size() == 4, "bounded detection and Steam deduplication");
        Require(Find(found, anker).games == (COD1 | UO), "Windows AnkerGames download and valid UO");
        Require(Find(found, custom).source == Source::Anker, "registered custom AnkerGames path");
        Require(Find(found, thirdAnker).source == Source::Anker, "custom AnkerGames download root");
        Require(Find(found, steamGame).source == Source::Steam, "Steam secondary Unicode library");
        Require(Add(found, (steamGame / L".").wstring(), Source::Manual, true) &&
                found.size() == 4 && Find(found, steamGame).source == Source::Steam,
                "manual duplicate must preserve automatic source");
        Require(!Add(found, incomplete.wstring(), Source::Manual, true), "CoDMP alone must be rejected");
        Require(!Add(found, invalidMain.wstring(), Source::Manual, true), "invalid Main archive must be rejected");
        Require(!Add(found, L"relative\\folder", Source::Manual, true), "relative path must be rejected");
        Require(!Add(found, L"\\\\server\\share", Source::Manual, true), "network path must not be probed");
        puts("PASS Windows setup discovery: AnkerGames download/profile, Steam secondary, Unicode, cases and validation");
    } catch (const std::exception& error) {
        fprintf(stderr, "%s\n", error.what());
        result = 1;
    }
    fs::remove_all(base);
    return result;
}
