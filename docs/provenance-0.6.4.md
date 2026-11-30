# CoDCoop 0.6.4 licenses and distribution / Lizenzen und Weitergabe

[English](#english) · [Deutsch](#deutsch)

## English

This record closes the distribution question for the 0.6.4 packages: it lists
which third-party components are bundled, which license, notice or readme file
accompanies each component, and where that file sits inside the installed
suite. The packages ship those files unchanged since v0.6.3. Nothing in this
document replaces a license text; the shipped texts are authoritative.

### Published packages

| Package | SHA-256 |
| --- | --- |
| `Install-CoD-Coop-Windows-x86_64.zip` | `c4d32e5ab32edfe8158d33a8b48713235f0ce090b6851c60887b7da714c41413` |
| `Install-CoD-Coop-Linux-x86_64.AppImage` | `15237b2470b05da9f3b512f829038dcde049aa77f680680d5279d8684c597fb3` |
| `CoDUO-YAP-633d5517-source.zip` | `1b4e17af211842bb11290595177f9edb86f2c01030f973854a91d77c3280ac3c` |

The packages were built from commit `aaca7ff9` with the launcher build id
`6822d3fc`. The runtime locks for both packages record every staged file with
its SHA-256: 393 entries on Windows and 552 on Linux, of which 75 respectively
103 are license, notice, copyright or copying files.

### Bundled components and their notices

| Component | License or basis | File inside the installation |
| --- | --- | --- |
| CoDCoop mod, setup and launcher | MIT | `coop/licenses/CoDCoop-MIT.txt` |
| nlohmann/json | MIT | `coop/licenses/nlohmann-json-MIT.txt` |
| CoDUO-YAP plugin | GNU GPL v3 plus corresponding source | `coop/licenses/yap/LICENSE`, `coop/licenses/yap/NOTICE.md`, release asset `CoDUO-YAP-633d5517-source.zip` |
| PyInstaller | GPL v2 with bootloader exception | `coop/launcher/licenses/upstream/PyInstaller-COPYING.txt`, `coop/launcher/licenses/python-distributions/PyInstaller/` |
| PySide6 and Qt 6 | LGPL v3 / GPL v3 and Qt license texts | `coop/launcher/licenses/python-distributions/PySide6*/`, `coop/launcher/licenses/upstream/qt-license-texts/` |
| CPython 3.10–3.14 | PSF license | `coop/launcher/licenses/upstream/CPython-3.1*-LICENSE.txt` |
| altgraph | MIT | `coop/launcher/licenses/upstream/altgraph-LICENSE.txt` |
| cffi, cryptography, packaging, pefile, pycparser, pyinstaller-hooks-contrib, shiboken6, typing_extensions | their own licenses | `coop/launcher/licenses/python-distributions/` |
| AppImage runtime, libfuse, squashfuse, libzstd, musl | MIT and upstream licenses | `coop/launcher/licenses/appimage-runtime/` (Linux) |
| Distribution libraries of the Linux bundle | Debian copyright files | `coop/launcher/licenses/common-licenses/`, `coop/launcher/licenses/linux-packages/` (Linux) |
| Collected runtime notices | generated inventory | `coop/launcher/licenses/runtime-notices.json` |

Hashes of the central notices, identical in both packages:

| File | SHA-256 |
| --- | --- |
| `coop/licenses/CoDCoop-MIT.txt` | `2a4c7f66fc780948eede98b7ee25a41b6a2da1c659408d829f1f2218396841fb` |
| `coop/licenses/nlohmann-json-MIT.txt` | `46a65cffd1ea955132d95a8dd921640714a8d6b537d2e4e482d31145ae95b603` |
| `coop/licenses/yap/LICENSE` | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| `coop/licenses/yap/NOTICE.md` | `06628f126880ba22ae643a276ba88625b3fafbc1c9ae112c09fb6f8dd55bfacc` |

### Bundled game content from third-party campaigns

The suite carries 21 selected third-party paths shared by both packages: two
additional visual mod archives, seven English language archives, two original
campaign mod archives, and ten original executables and engine modules. Their
own documentation ships next to them:

| File | SHA-256 |
| --- | --- |
| `sp_improved/readme.txt` | `2cf5e21a3cf03cecc2f02328b9c870dde27e4adb3a2acc8d23f9673dd69928ac` |
| `sp_improved/eWeapons/README.txt` | `f33e0d88b6c43dfc9dd36129d435109c112c2e13767df70cf06168484dac6059` |
| `eWeapons/README.txt` | `29b9827055473f77cd0cbe9a94e97f92fd0102299c1b75e615a5c84aa14d7be9` |
| `UnitedFronts/Readme-UnitedFronts.txt` | `ce75eda077ee584d3c9430918b0ce8f85d3e95bba5b1ed69b00facb0e95aeb35` |

The two shipped campaign PK3s match the GitHub Extras ZIP members by SHA-256,
and the complete GitHub ZIP matches its pinned digest. The original
executables, engine modules and language archives are the player's retail game
files that setup stages for patching and rollback; the project does not license
them separately.

### Owner confirmation

Benny confirmed on 2026-11-30 that the project holds the licenses for all
bundled third-party groups and that the relevant license, notice and readme
files continue to ship with the installers. That confirmation covers the exact
files listed above and the assets identified by the hashes in this document.
The 0.6.4 publication is based on it.

### Keeping the notices in future builds

The packaging code copies the notices automatically, so a rebuild cannot drop
them:

- `tools/stage_suite.py` copies `third_party/yap`, `LICENSE`,
  `installer/vendor/LICENSE.nlohmann-json`, the campaign readmes and the
  eWeapons readmes into the suite.
- `tools/package-appimage.sh` generates `runtime-notices.json` from the actual
  interpreter and ELF set and copies `third_party/appimage` into the bundle.
- `tools/build-launcher.py` and the PyInstaller collection keep the
  distribution license texts.

Verification for a later build: compare the new `coop/runtime-lock.json`
against `run/qa-mainline064-run31/evidence/runtime-lock-{windows,linux}.json`
and confirm that the four notices above are present with unchanged hashes.

## Deutsch

Dieser Nachweis schließt die Weitergabefrage für die 0.6.4-Pakete: Er listet,
welche Fremdkomponenten enthalten sind, welche Lizenz-, Hinweis- oder
Readme-Datei dazugehört und wo sie in der installierten Suite liegt. Die Pakete
liefern diese Dateien unverändert seit v0.6.3 mit. Dieses Dokument ersetzt
keinen Lizenztext; maßgeblich sind die mitgelieferten Texte.

### Veröffentlichte Pakete

| Paket | SHA-256 |
| --- | --- |
| `Install-CoD-Coop-Windows-x86_64.zip` | `c4d32e5ab32edfe8158d33a8b48713235f0ce090b6851c60887b7da714c41413` |
| `Install-CoD-Coop-Linux-x86_64.AppImage` | `15237b2470b05da9f3b512f829038dcde049aa77f680680d5279d8684c597fb3` |
| `CoDUO-YAP-633d5517-source.zip` | `1b4e17af211842bb11290595177f9edb86f2c01030f973854a91d77c3280ac3c` |

Die Pakete wurden aus Commit `aaca7ff9` mit der Launcher-Build-Kennung
`6822d3fc` gebaut. Die Laufzeitprüfdateien beider Pakete erfassen jede
bereitgestellte Datei mit SHA-256: 393 Einträge unter Windows und 552 unter
Linux, davon 75 beziehungsweise 103 Lizenz-, Hinweis-, Copyright- oder
Copying-Dateien.

### Enthaltene Komponenten und ihre Hinweise

| Komponente | Lizenz oder Grundlage | Datei in der Installation |
| --- | --- | --- |
| CoDCoop-Mod, Setup und Launcher | MIT | `coop/licenses/CoDCoop-MIT.txt` |
| nlohmann/json | MIT | `coop/licenses/nlohmann-json-MIT.txt` |
| CoDUO-YAP-Plugin | GNU GPL v3 und zugehöriger Quellcode | `coop/licenses/yap/LICENSE`, `coop/licenses/yap/NOTICE.md`, Release-Datei `CoDUO-YAP-633d5517-source.zip` |
| PyInstaller | GPL v2 mit Bootloader-Ausnahme | `coop/launcher/licenses/upstream/PyInstaller-COPYING.txt`, `coop/launcher/licenses/python-distributions/PyInstaller/` |
| PySide6 und Qt 6 | LGPL v3 / GPL v3 und Qt-Lizenztexte | `coop/launcher/licenses/python-distributions/PySide6*/`, `coop/launcher/licenses/upstream/qt-license-texts/` |
| CPython 3.10–3.14 | PSF-Lizenz | `coop/launcher/licenses/upstream/CPython-3.1*-LICENSE.txt` |
| altgraph | MIT | `coop/launcher/licenses/upstream/altgraph-LICENSE.txt` |
| cffi, cryptography, packaging, pefile, pycparser, pyinstaller-hooks-contrib, shiboken6, typing_extensions | jeweilige Lizenzen | `coop/launcher/licenses/python-distributions/` |
| AppImage-Runtime, libfuse, squashfuse, libzstd, musl | MIT und Lizenztexte der Upstreams | `coop/launcher/licenses/appimage-runtime/` (Linux) |
| Distributionsbibliotheken des Linux-Pakets | Debian-Copyright-Dateien | `coop/launcher/licenses/common-licenses/`, `coop/launcher/licenses/linux-packages/` (Linux) |
| Gesammelte Laufzeithinweise | erzeugte Übersicht | `coop/launcher/licenses/runtime-notices.json` |

Prüfsummen der zentralen Hinweise, in beiden Paketen identisch:

| Datei | SHA-256 |
| --- | --- |
| `coop/licenses/CoDCoop-MIT.txt` | `2a4c7f66fc780948eede98b7ee25a41b6a2da1c659408d829f1f2218396841fb` |
| `coop/licenses/nlohmann-json-MIT.txt` | `46a65cffd1ea955132d95a8dd921640714a8d6b537d2e4e482d31145ae95b603` |
| `coop/licenses/yap/LICENSE` | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| `coop/licenses/yap/NOTICE.md` | `06628f126880ba22ae643a276ba88625b3fafbc1c9ae112c09fb6f8dd55bfacc` |

### Enthaltene Spielinhalte aus Fremdkampagnen

Die Suite enthält 21 ausgewählte Fremdpfade, die beide Pakete teilen: zwei
zusätzliche visuelle Mod-Archive, sieben englische Spracharchive, zwei
Original-Kampagnenarchive und zehn Original-Programm- und Engine-Dateien. Die
zugehörigen Hinweise liegen daneben:

| Datei | SHA-256 |
| --- | --- |
| `sp_improved/readme.txt` | `2cf5e21a3cf03cecc2f02328b9c870dde27e4adb3a2acc8d23f9673dd69928ac` |
| `sp_improved/eWeapons/README.txt` | `f33e0d88b6c43dfc9dd36129d435109c112c2e13767df70cf06168484dac6059` |
| `eWeapons/README.txt` | `29b9827055473f77cd0cbe9a94e97f92fd0102299c1b75e615a5c84aa14d7be9` |
| `UnitedFronts/Readme-UnitedFronts.txt` | `ce75eda077ee584d3c9430918b0ce8f85d3e95bba5b1ed69b00facb0e95aeb35` |

Die beiden mitgelieferten Kampagnen-PK3s stimmen per SHA-256 mit den
Mitgliedern des GitHub-Extras-ZIP überein, das vollständige GitHub-ZIP mit
seiner festgelegten Prüfsumme. Die Original-Programmdateien, Engine-Module und
Spracharchive sind die Retail-Spieldateien der Spieler, die das Setup zum
Patchen und Zurücknehmen bereitstellt; das Projekt lizenziert sie nicht
gesondert.

### Bestätigung des Inhabers

Benny hat am 30.11.2026 bestätigt, dass die Lizenzen für alle enthaltenen
Fremdgruppen vorliegen und dass die zugehörigen Lizenz-, Hinweis- und
Readme-Dateien weiterhin mit den Installern ausgeliefert werden. Diese
Bestätigung gilt für die oben genannten Dateien und die über die Prüfsummen
belegten Pakete. Darauf beruht die Veröffentlichung von 0.6.4.

### Hinweise in künftigen Builds erhalten

Der Verpackungscode kopiert die Hinweise automatisch, ein Neubau kann sie also
nicht verlieren:

- `tools/stage_suite.py` kopiert `third_party/yap`, `LICENSE`,
  `installer/vendor/LICENSE.nlohmann-json`, die Kampagnen-Readmes und die
  eWeapons-Readmes in die Suite.
- `tools/package-appimage.sh` erzeugt `runtime-notices.json` aus dem
  tatsächlichen Interpreter- und ELF-Satz und kopiert `third_party/appimage`
  ins Bundle.
- `tools/build-launcher.py` und die PyInstaller-Sammlung behalten die
  Lizenztexte der Distributionen.

Prüfung für einen späteren Build: die neue `coop/runtime-lock.json` gegen
`run/qa-mainline064-run31/evidence/runtime-lock-{windows,linux}.json`
abgleichen und bestätigen, dass die vier Hinweise oben mit unveränderten
Prüfsummen vorhanden sind.
