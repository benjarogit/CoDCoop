# Gemeinsam spielen mit CoDCoop

[Installation](setup.de.md#installation) · [CoDCoop starten](setup.de.md#codcoop-starten) · [Probleme beim Beitritt](#probleme-beim-beitritt) · [English](connect.md)

## Verbindung auswählen

| Wo spielt ihr? | Was der Mitspieler verwendet |
| --- | --- |
| Im selben WLAN oder kabelgebundenen Netz | [Heimnetz (LAN)](#im-selben-heimnetz), z. B. `192.168.1.50:28960` |
| Von verschiedenen Anschlüssen, mit der Einrichtung im Launcher | [Tailscale-IPv4](#über-tailscale), z. B. `100.64.10.20:28960` |
| Von verschiedenen Anschlüssen, über Steam-Freunde | [Steam-Einladung oder Steam-ID](#steam) |
| Von verschiedenen Anschlüssen, mit UDP-Portweiterleitung beim Host | [Öffentliche IPv4](#über-das-internet-per-direkt-ip), z. B. `203.0.113.42:28960` |

Die Adressen sind Beispiele. Verwendet die Adresse der Person, die euer Spiel hostet.

## Hosten und beitreten

Alle brauchen dieselbe CoDCoop-Version. Für eine neue Gruppe startet ihr die gemeinsame Kampagne im Launcher. Wenn ihr ab 0.6.4 über die IP-Adresse beitretet, öffnet der Launcher den Abschnitt des Hosts innerhalb der gemeinsamen CoDCoop-Kampagne. Muss er das Spiel neu öffnen, zeigt er den Grund an. Lasst den Launcher offen, bis die Mission spielbereit ist.

In 0.6.4 wählst du unter **Verbindungsweg** die passende Adresse und Einrichtung. In 0.6.3 verwendet der Host die direkt sichtbaren Adresszeilen. Mitspieler können die Kampagne des Hosts unter **Erweiterte Startoptionen → Kampagnenvariante** wählen.

1. **Host:** Wähle unter **Spielweise** **Spiel hosten**. Wähle einen **Verbindungsweg**, teile deine Adresse und klicke auf **Kampagne starten**. Wähle im Spielmenü **Co-op**, um deine Lobby zu sehen. Wenn du das Spiel direkt über Steam geöffnet hast, wähle dort **Spiel hosten** (**Host game**), um die Lobby zu öffnen. Du kannst auch zuerst eine Mission starten oder laden und deine Mitspieler danach beitreten lassen.
2. **Mitspieler:** Wähle im Launcher **Spiel beitreten**, trage die **Host-Adresse** ein und klicke auf **Kampagne beitreten**. Wenn die passende Kampagne bereits offen ist, geht es im Spiel über **Co-op → Host-Adresse → Beitreten** (**Host IP → Join**). Für Einladungen folge den [Steam-Schritten](#steam).
3. **Wenn ihr euch in der Lobby trefft:** Warte, bis die Mitspieler in der Liste stehen. Der Host geht zurück ins Spielmenü und startet oder lädt eine Mission. Die wartenden Mitspieler folgen automatisch.

Beim Beitritt über den Launcher übergibt er die Adresse direkt an das Spiel. Das Adressfeld im Spiel braucht ihr nur, wenn ihr den Beitritt dort startet. Wenn ihr das Spiel über den CoDCoop Launcher gestartet habt, lasst ihn offen, damit die Gruppe einem Kampagnenwechsel folgen kann. Wenn sich beide in derselben Mission bewegen können, steht die Verbindung.

<details>
<summary>Beispiele aus dem Launcher 0.6.4 anzeigen</summary>

**Host.** Wähle einen **Verbindungsweg** und kopiere die Adresse für deinen Mitspieler.

![CoDCoop Launcher auf Spiel hosten mit dem Verbindungsweg Heimnetz und der Schaltfläche Kampagne starten](screenshots/coop-launcher-host-de.png)

**Mitspieler.** Wähle **Spiel beitreten**, füge die Adresse samt Port ein und klicke auf **Kampagne beitreten**.

![CoDCoop Launcher auf Spiel beitreten mit Beispieladresse im Feld Host-Adresse und der Schaltfläche Kampagne beitreten](screenshots/coop-launcher-join-de.png)

</details>

![Ein Mitspieler namens Jäger in der Trainingsmission von United Offensive](screenshots/coop-training.jpg)

*CoDCoop-0.6.4-Test mit zwei Spielern in United Offensive aus Sicht des Gasts.*

Schalte im **Co-op**-Menü des Spiels **Mitspielernamen** aus, um die Namen auf deinem Bildschirm auszublenden.

## Im selben Heimnetz

1. **Host:** Wähle unter **Verbindungsweg** **Heimnetz** und klicke auf **Kopieren** und teile die Adresse samt Port, zum Beispiel `192.168.1.50:28960`.
2. **Mitspieler:** Füge sie als **Host-Adresse** ein und klicke auf **Kampagne beitreten**. Beide Rechner müssen sich im erreichbaren Heimnetz befinden. Ein Gast-WLAN kann die Geräte voneinander trennen.
3. Falls der Beitritt abläuft, erlaube auf dem Host eingehendes **UDP 28960** in der Firewall. Im Heimnetz braucht ihr keine Portweiterleitung im Router.

## Über das Internet per Direkt-IP

1. **Host:** Leite im Router den externen Port **UDP 28960** auf den internen Port **28960** des Rechners weiter, auf dem CoDCoop läuft. Fragt der Router nach einer Adresse, nimm die IP unter **Heimnetz (LAN)** ohne Port.
2. Erlaube eingehendes **UDP 28960** in der Firewall des Hosts, wenn sie eingehenden Verkehr blockiert. Unter Windows öffnest du `wf.msc` und wählst **Eingehende Regeln → Neue Regel → Port → UDP**. Gib `28960` ein und erlaube die Verbindung für das aktive Netzwerkprofil. Unter Linux mit UFW führst du `sudo ufw allow 28960/udp` aus. [Windows-Firewall-Anleitung](https://learn.microsoft.com/de-de/windows/security/operating-system-security/network-security/windows-firewall/configure) · [Ubuntu-Firewall-Anleitung](https://documentation.ubuntu.com/server/how-to/security/firewalls/)
3. Starte eine Partie als Host und lade eine Mission. Wähle im Launcher unter **Verbindungsweg** **Öffentliche IPv4 (Portweiterleitung)** und klicke auf **Ermitteln und kopieren**. Schicke die vollständige Adresse an deinen Mitspieler. Falls der Router einen anderen externen Port zugewiesen hat, ersetze den kopierten Port. Bei extern `3202` auf intern `28960` sendest du zum Beispiel `203.0.113.42:3202`.
4. **Mitspieler:** Wähle an einem zweiten Internetanschluss **Spiel beitreten**, füge die Adresse unter **Host-Adresse** ein und klicke auf **Kampagne beitreten**. Die Portweiterleitung richtet nur der Host ein.

<details>
<summary>FRITZ!Box-Beispiel und Erreichbarkeit testen</summary>

- Öffne in der FRITZ!Box **Internet → Freigaben → Portfreigaben**, wähle den Host-Rechner und füge die UDP-Freigabe hinzu. Prüfe nach dem Speichern, welchen IPv4-Port der Router extern anzeigt. [FRITZ!Box-Anleitung](https://fritz.com/apps/knowledge-base/FRITZ-Box-4040/893_Statische-Portfreigaben-in-FRITZ-Box-einrichten/)
- Der Launcher ermittelt die öffentliche Adresse. Prüfe die Erreichbarkeit, indem du einer laufenden Mission von einem zweiten Anschluss aus beitrittst, zum Beispiel mit einem zweiten Rechner am Handy-Hotspot.
- Läuft der Beitritt ab, prüfe die aktuelle LAN-Adresse des Hosts, die Weiterleitung im Router und die Firewall. Nutzt der Anbieter eine geteilte IPv4 (CGNAT oder DS-Lite) und stellt keinen eingehenden IPv4-Port für das Spiel bereit, nutze [Steam](#steam) oder [Tailscale](#über-tailscale). [FRITZ!Box-Anschluss prüfen](https://fritz.com/apps/knowledge-base/fritz-box-6660-cable/1083_Kein-Zugriff-uber-Portfreigabe-auf-FRITZ-Heimnetz)

</details>

## Steam

**Steam-Adresse teilen.** Melde dich bei Steam an. Gehe im CoDCoop Launcher auf **Spiel hosten**, wähle **Steam** als **Verbindungsweg** und klicke auf **Kopieren**. Schick die Adresse an den Mitspieler. Er fügt sie unter **Host-Adresse** ein. Das Feld akzeptiert auch eine SteamID64 oder einen numerischen Steam-Profillink. Falls der Launcher dein Steam-Konto nicht erkennt, findest du die SteamID64 mit der Anleitung von Steam. [Steam-Support](https://help.steampowered.com/de/faqs/view/2816-BE67-5B69-0FEC)

**Per Einladung beitreten.**

1. Meldet euch mit getrennten Steam-Konten an und fügt euch als Freunde hinzu. Falls Steam die Installation von Spacewar verlangt, öffnet angemeldet `steam://install/480` und wartet, bis Steam fertig ist.
2. **Host:** Aktiviere für den Spieleintrag das Steam-Overlay und starte den Eintrag über Steam. Wähle **Co-op → Spiel hosten** (**Host game**) und lade eine Mission. Öffne mit **Umschalt+Tab** das Overlay, wähle deinen Freund und klicke auf **Zum Spiel einladen**.
3. **Mitspieler:** Öffne dieselbe Kampagne mit dem CoDCoop Launcher, bevor du die Einladung annimmst. Klicke im Steam-Chat auf **Spiel spielen**. Wenn im **Co-op**-Menü **Join [Name]** erscheint, kannst du auch dort beitreten.

<details>
<summary>Steam-Eintrag für deine Kampagne einrichten</summary>

Wähle in Steam **Spiele → Steam-fremdes Spiel meiner Bibliothek hinzufügen → Durchsuchen** und wähle die EXE im installierten Spielordner. Für die CoDCoop-Kampagne verwendest du `CoDUOSP.exe` mit `+set fs_game sp_improved +set coop_mainline 1` unter **Eigenschaften → Startoptionen**. Unter Linux braucht der Eintrag außerdem Proton und die CoDCoop-Startoptionen für Grafik und Mod-DLL. [Proton und Steam einrichten](linux.de.md#4-steam-einrichten) · [Valve zum Overlay](https://partner.steamgames.com/doc/features/overlay)

</details>

Falls Steam einen separaten **Spacewar**-Einrichtungsdialog öffnet, startet CoDCoop und nehmt die Einladung erneut an. Die Anzeige Spacewar bedeutet, dass das Spiel bei Steam angemeldet ist. Prüft, ob beide in derselben Mission landen.

Das Spiel begrenzt Steam-Anzeigenamen auf 31 Byte aus seinem Zeichensatz. Unterstützte Buchstaben wie **ä** und **ç** bleiben erhalten. Das Spiel lässt nicht unterstützte Zeichen weg. Für deinen eigenen Namen in der Lobby und in einer Mission verwendet CoDCoop den eingestellten Spielernamen, wenn kein lesbarer Name übrig bleibt.

## Über Tailscale

Mit Tailscale könnt ihr aus getrennten Netzen spielen, ohne am Router einen Port weiterzuleiten. Wähle als Host unter **Verbindungsweg** **Tailscale (getrennte Netze)**. Öffne als Mitspieler **Über Tailscale spielen**.

### Beide richten Tailscale ein

1. Falls Tailscale fehlt, klickt auf **Tailscale installieren** und folgt der offiziellen Einrichtung für euer System.
2. Falls Tailscale getrennt ist, klickt auf **Tailscale verbinden**. Unter Windows und Linux startet der Launcher Tailscale und öffnet bei Bedarf die Anmeldeseite. Bestätigt die Systemabfrage, wenn Linux Administratorrechte verlangt. Ist die Abfrage nicht verfügbar, führt `sudo tailscale up` im Terminal aus. Sobald Tailscale verbunden ist, wechselt ihr zurück zu CoDCoop. [Windows einrichten](https://tailscale.com/docs/install/windows) · [Linux einrichten](https://tailscale.com/docs/install/linux)

![CoDCoop-Hostansicht mit Tailscale als Verbindungsweg und der Schaltfläche Tailscale verbinden](screenshots/coop-launcher-tailscale-de.png)

### Der Host teilt die Spieladresse

1. Wähle **Spiel hosten**. Über **Kopieren** in der Tailscale-Zeile kopierst du deine Spieladresse, zum Beispiel `100.64.10.20:28960`. Schick sie deinem Mitspieler.
2. Nutzt dein Mitspieler ein eigenes Tailscale-Konto, klicke in der Tailscale-Anleitung auf **Gerät teilen**. CoDCoop öffnet die Geräteseite für die Adresse aus dem Launcher. Wähle **Share → Copy invite link → Copy share link**. Erstelle für jeden Mitspieler einen eigenen Link oder aktiviere **Reusable link**, damit mehrere Mitspieler denselben Link annehmen können. Teile die Links privat und kehre zu CoDCoop zurück. Mitspieler mit vorhandenem Zugriff können direkt die Spieladresse verwenden. [Tailscale-Gerätefreigabe](https://tailscale.com/docs/features/sharing)
3. Klicke auf **Kampagne starten** und lade eine Mission.

### Der Mitspieler nimmt an und tritt bei

1. Hat dir der Host einen Freigabelink geschickt, klicke in CoDCoop auf **Freigabelink öffnen**. Füge den Link ein und nimm die Gerätefreigabe im Browser mit deinem eigenen Tailscale-Konto an.
2. Füge die kopierte Spieladresse unter **Host-Adresse** ein und klicke auf **Kampagne beitreten**. Zeigt deine Tailscale-App für das freigegebene Gerät eine andere IPv4, verwende diese Adresse. CoDCoop verwendet ohne Portangabe UDP `28960`.

<details>
<summary>Tailscale-Verbindung prüfen</summary>

Ein erfolgreicher Beitritt über die Tailscale-IPv4 mit beiden Geräten im Heimnetz bestätigt, dass CoDCoop über Tailscale funktioniert. Prüft den Weg zwischen zwei Anschlüssen zusätzlich mit einem Mitspieler, der über seinen eigenen Anschluss oder einen Mobilfunk-Hotspot verbunden ist.

Führe `tailscale ping 100.64.10.20` mit der tatsächlichen Host-Adresse aus, ohne den Spielport. Antwortet Tailscale und scheitert der Spielbeitritt trotzdem, prüft, ob das Spiel hostet und die Host-Firewall UDP 28960 erlaubt. Wenn ihr eigene Tailscale-Zugriffsregeln nutzt, prüft auch, ob eure Mitspieler den Spielport erreichen dürfen. Während der Partie zeigt `tailscale status`, ob die Verbindung direkt, über einen DERP-Relay oder über einen Peer-Relay läuft. Relays können die Verzögerung erhöhen. [Tailscale-Verbindungsarten](https://tailscale.com/docs/reference/connection-types)

</details>

## Probleme beim Beitritt

- **Windows zeigt `WIN_IMPROPER_QUIT_TITLE` oder `WIN_IMPROPER_QUIT_BODY`.** Das Spiel wurde zuletzt nicht sauber beendet und fragt nach dem abgesicherten Modus. Wähle **No (Nein)**, wenn es mit deinen aktuellen Einstellungen zuvor lief. Wähle **Yes (Ja)**, wenn es mit den aktuellen Anzeigeeinstellungen nicht startet. Der abgesicherte Modus kann Grafik- und Toneinstellungen ändern. Wähle **Cancel (Abbrechen)**, um diesen Startversuch zu beenden.
- **„Campaign is not prepared“.** Schließe `CoDMP.exe`, falls du den Standard-Mehrspielermodus gestartet hast. Öffne den CoDCoop Launcher, wähle die Kampagne des Hosts und klicke auf **Installation prüfen**. Wenn eine Datei fehlt, führe das Setup erneut aus.
- **Nach „Kampagne wird gestartet“ bleibst du im Hauptmenü.** Prüfe beim IP-Beitritt die Adresse und den Port. Wenn die Kampagne bereits offen ist, verwende **Co-op → Host-Adresse → Beitreten** (**Host IP → Join**). Bei Steam lasst ihr CoDCoop auf beiden Rechnern offen und nehmt die Einladung erneut an.
- **Die Verbindung läuft ab.** Prüft, ob der Host eine Lobby oder Mission geöffnet hat. Bei öffentlicher IP kontrolliert ihr die UDP-Regel im Router und die Host-Firewall. Bei Tailscale hilft dessen Ping-Prüfung.
- **Ihr braucht weitere Hilfe.** Sichert auf beiden Rechnern `codcoop.log` und, falls vorhanden, `codcoop_join.log` aus dem Ordner neben `CoDSP.exe`. Gebt CoDCoop-Version, Kampagne und Verbindungsweg an.

<details>
<summary>Konsole öffnen</summary>

Drücke während einer Mission **P**, wenn die Taste beim Einrichten der Belegung frei war. Die ursprüngliche Taste unter **Esc** (auf deutschen Tastaturen meist **^**) funktioniert auch im Menü. Aktiviere bei Bedarf **Konsole** in den Spieloptionen. Um **P** neu zu belegen, gib in der Konsole `bind p coopconsole` ein.

</details>

<details>
<summary>Getestete Verbindungswege für 0.6.3</summary>

Der Steam-ID-Beitritt wurde mit zwei Konten von einer Windows-VM zu einem Linux-Host über Steam Relay geprüft. Die beiden Rechner nutzten denselben physischen Internetanschluss. Die Release-Notizen führen die noch offenen Prüfungen für den endgültigen Build auf, darunter die Overlay-Einladung, den Spielbeitritt per öffentlicher IPv4 über zwei physische Anschlüsse und den Spielbeitritt in einem echten Tailscale-Netz. [Teststand im Release](https://github.com/benjarogit/CoDCoop/releases/tag/v0.6.3)

</details>
