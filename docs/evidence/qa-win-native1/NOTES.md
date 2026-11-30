# Native Windows acceptance — status 2026-11-26

Ziel: das 0.6.0-Paket (`Install-CoD-Coop.exe`, SHA256
`013b66a0…`) und Coop-Smokes **nativ** unter Windows 11 prüfen
(QEMU/KVM, UEFI + TPM 2.0, Windows 11 Pro 26H2, Build 26300).

## Ergebnis

| Prüfung | Ergebnis |
| --- | --- |
| Unattended-Installation von Windows 11 Pro | PASS |
| Frisches Basisspiel `C:\CoDTest060` (ohne Suite) | PASS |
| `Install-CoD-Coop.exe --yes --game C:\CoDTest060 --suite-source …` | Exit 0, „installation complete; required suite files verified." |
| `coop\suite-check.exe check C:\CoDTest060` **nach** allen QA-Läufen | Exit 0, alle Pflichtdateien mit erwarteten SHA256 |
| Coop-Smoke CoD 1 `training`, **4 Spieler** | **PASS** |
| Coop-Smoke UO `training`, 2 Spieler | **PASS** |
| Coop-Smoke SP Improved `training`, 2 Spieler | **PASS** |
| Coop-Smoke United Fronts `training`, 2 Spieler | **PASS** |

Die Smokes nutzen denselben Runner (`tools/qa_coop_windows.py`) und dieselben
Prädikate wie die Wine-Läufe (`tools/qa_coop.py`): echter Connect, fortlaufende
Remote-Command-Uhren, Bewegung jedes Joiners über echte Eingabe, verworfene
Pakete nicht reservierter Endpunkte und sauberes Herunterfahren aller Prozesse.

| Variante | Spieler | Bewegung der Joiners |
| --- | --- | --- |
| CoD 1 | 4 | 172,3 / 229,9 / 110,1 Einheiten |
| UO | 2 | 200,0 Einheiten |
| SP Improved | 2 | 154,4 Einheiten |
| United Fronts | 2 | 173,2 Einheiten |

Ein PASS ist ein Verbindungs-/Liveness-/Bewegungs-Smoke, **kein**
Kampagnen-Durchspiel und keine Aussage über einzelne Missionen.

`cod1/`, `uo/` und `sp_improved/` enthalten zusätzlich die ersten
Drei-Varianten-Smokes gegen das damalige dev.6-Paket (134,9 / 182,9 / 164,2
Einheiten). Sie bleiben als Zwischenstand erhalten; die Abnahme des
veröffentlichten Pakets sind `four_players/`, `uo_060/`, `sp_improved_060/` und
`united_fronts/`.

## Umgebung der VM

- QEMU 11.1.3, `-machine pc,accel=kvm`, 8 vCPU, 8 GB, OVMF + swtpm (TPM 2.0).
- Grafik: `-vga std` (Microsoft Basic Display Adapter), **keine GPU**.
- Audio: `-audiodev driver=none,id=snd0 -device intel-hda -device hda-duplex`
  (seit 26.11. in `vm.sh`; ohne Audiogerät ist die SP-Soundinitialisierung fatal).
- Netz: `e1000` + user-net, WinRM auf `127.0.0.1:55985`, HTTP-Transfer vom Host
  über `http://10.0.2.2:8088`.

## Was für den Gameplay-Smoke nötig war

1. **Mesa x86 25.3.6 (MSVC-Build)**, kopiert in die QA-Kopien
   (`--mesa-dir`), Treiber `GALLIUM_DRIVER=llvmpipe`.
2. **`MESA_EXTENSION_MAX_YEAR=2005`**: CoD 1 bricht mit der vollen
   Mesa-Extension-Liste ab; die Begrenzung auf den Stand 2005 ist genau die
   Erwartung des Spiels.
3. **`miles/` im Spielordner**: unser zusammengestellter Windows-Payload hatte
   den Ordner nicht, dadurch meldete Miles `available 3D providers:` leer und
   die SP-Soundinitialisierung brach ab. Ein echter Install enthält ihn.
4. **`dxil.dll` + `spirv_to_dxil.dll`** neben `libgallium_wgl.dll` werden
   mitkopiert, wenn der Mesa-Ordner sie enthält (der Runner kopiert sie jetzt
   optional mit).

## Verworfene Wege (mit Beleg)

| Weg | Ergebnis |
| --- | --- |
| Mesa 26.3.1 **llvmpipe** (MinGW-x86 ohne LLVM) | `GLW_ChoosePFD` → `-1 PFDs found` → „Could not load OpenGL" |
| Mesa 26.3.1 **softpipe** | `0xC00000FD` (Stack Overflow) in der GL-Initialisierung |
| Mesa 26.3.1 **d3d12** (WARP) | GL 4.6 initialisiert, dann `0xC0000005` in `CoDSP.exe+0x11e04a` (`fputc`-Pfad) |
| Mesa 25.3.6 **d3d12** (WARP) | `R_Init` fertig, dann `0xC0000005` in `libgallium_wgl.dll+0x941f3` beim Laden der Oberflächen (Host und Joiner, gleicher Offset) |
| Mesa 25.3.6 **llvmpipe** | **stabil**, alle vier Varianten PASS |
| `virtio-vga-gl` / virgl | für Windows-Gäste nicht nutzbar: der ausgelieferte `viogpudo` ist ein reiner Display-Treiber ohne OpenGL-ICD; der OpenGL-Treiber existiert nur als offener, nicht gemergter PR (virtio-win#943) mit gepatchtem Host-virglrenderer und bekannten Abstürzen |

Ohne GPU und ohne funktionierenden Mesa-D3D12-Pfad bleibt **llvmpipe** der
einzige stabile Software-Renderer in dieser VM.

## Evidence

```
run/qa-win-native1/
  NOTES.md                     diese Datei
  four_players/                CoD 1, 4 Spieler, 0.6.0
  uo_060/                      UO, 2 Spieler, 0.6.0
  sp_improved_060/             SP Improved, 2 Spieler, 0.6.0
  united_fronts/               United Fronts, 2 Spieler, 0.6.0
  cod1/, uo/, sp_improved/     frühere dev.6-Smokes (Zwischenstand)
  evidence/                    frühere Fehlversuche (d3d12, softpipe, Probe-Läufe)
```

Je Lauf gesichert: `result.json`, `provenance.json` (Runner- und Mesa-Hashes),
`before.json`/`after.json` (Native-Zustand aller Slots), `host/codcoop.log`,
`join*/codcoop_join.log`, `*/qa-state.json` und die `console.log` der jeweiligen
Variante (`Main/`, `uo/`, `sp_improved/`, `UnitedFronts/`).

`evidence/` enthält die Fehlversuche: `win1-d3d12*`, `win2*` (softpipe),
`probe9-core-vs-nocore.out` (Absturz mit und ohne Core identisch),
`probe11-vanilla.out` + `vanilla-console.log` (Vanilla-Spiel ohne Mod stirbt an
derselben Stelle) und `win3-extcap*`.

## Reproduktion

Host:

```
cd /mnt/intern-1tb/.cod-work/winvm
setsid nohup ./vm.sh start > vm.log 2>&1 < /dev/null &
```

Gast (Session 1, über eine geplante Aufgabe mit `-LogonType Interactive`):

```
set MESA_EXTENSION_MAX_YEAR=2005
set GALLIUM_DRIVER=llvmpipe
C:\CoopQA\python\python.exe C:\CoopQA\tools\qa_coop_windows.py ^
  --source C:\CoDTest060 --run C:\CoopQA\runs\winuf1 --players 2 ^
  --map training --variant united_fronts --mesa-dir C:\CoopQA\mesa2536
```

`--variant` ist `cod1`, `uo`, `sp_improved` oder `united_fronts`, `--players`
2 bis 4. Der Runner legt pro Spieler eine Kopie an, startet echte
`CoDSP.exe`/`CoDUOSP.exe`, prüft Connect, Liveness, Bewegung, Paketfilter und
Shutdown und schreibt `result.json`.

## Grenzen

- Kein vollständiger Kampagnen-Durchspiel auf Windows; die Abdeckung bleibt die
  Kapitel-Stichprobe unter Wine.
- Steam mit zwei echten Accounts ist weiterhin nicht getestet (eine lokale VM,
  ein Account).
- Die VM hat keine GPU; alle Aussagen gelten für den llvmpipe-Software-Renderer.
- Das Installationsziel `C:\CoDTest060` bleibt als Abnahme-Ordner stehen
  (Basis-Spiel + installierte Suite), die QA-Kopien wurden gelöscht.
