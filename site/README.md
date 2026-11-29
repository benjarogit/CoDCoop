# CoDCoop on GitHub Pages

The English website starts at `/` and the equivalent German version at `/de/`,
relative to the GitHub Pages project URL. The website uses static HTML. The
shared stylesheet and release script live alongside the pages. GitHub's
published release links work without JavaScript. The release script reads the
latest stable release from GitHub to show the version, publication date and any
available installers. Each matched installer shows its current GitHub download
count. The release section links the full changelog and shows a localized excerpt
when the release notes include a matching language heading.

The campaign screenshots are genuine CoDCoop test captures. The installation
and connection guides use localized setup and launcher screenshots from
`docs/screenshots`. When setup, the launcher, or an in-game menu changes, review the affected guide steps and replace the matching English and German screenshots in the same change. Label preview builds and keep example addresses and folders free of personal data.
The build copies only the listed website files and images into the public
artifact. It renders the setup, connection and Linux guides directly from
`docs/setup*.md`, `docs/connect*.md` and `docs/linux*.md`.

Die englische Startseite liegt unter `/`, die gleichwertige deutsche Fassung
unter `/de/`, jeweils relativ zur GitHub-Pages-Projektadresse. Beide Seiten
nutzen statisches HTML und teilen sich die Styles und das Release-Skript.
GitHubs Download-Links funktionieren auch ohne JavaScript. Das Skript liest
den neuesten stabilen GitHub-Release und zeigt dessen Version,
Veröffentlichungsdatum und verfügbare Installationspakete an. Jedes gefundene
Installationspaket zeigt seine Downloadzahl von GitHub. Der Downloadbereich
verlinkt die vollständige Änderungsliste und zeigt einen sprachlich passenden
Auszug, wenn die Versionshinweise einen Abschnitt für die Seitensprache enthalten.

Die Kampagnenbilder stammen aus CoDCoop-Tests im Spiel. Die Anleitung nutzt
die lokalisierten Setup- und Launcher-Bilder aus `docs/screenshots`. Wenn sich Setup, Launcher oder ein Spielmenü ändern, prüfe die betroffenen Anleitungsschritte und aktualisiere die passenden deutschen und englischen Screenshots in derselben Änderung. Kennzeichne Vorschau-Builds und verwende Beispieladressen und -ordner ohne persönliche Daten. Der Build übernimmt nur
die aufgelisteten Website-Dateien und Bilder in das öffentliche Artefakt.
Die Anleitungen zu Installation, Verbindung und Linux rendert er direkt
aus `docs/setup*.md`, `docs/connect*.md` und `docs/linux*.md`.

## Preview / Vorschau

Run these commands from the repository root. Both languages show the same
published GitHub release.

Führe die Befehle im Wurzelverzeichnis des Repositorys aus. Beide Fassungen
zeigen denselben veröffentlichten GitHub-Release.

```sh
preview_dir=$(mktemp -d)
python3 -m venv "$preview_dir/venv"
"$preview_dir/venv/bin/python" -m pip install -r site/requirements.txt
"$preview_dir/venv/bin/python" tools/build-project-site.py "$preview_dir/public"
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$preview_dir/public"
```

## GitHub Pages

Set the publishing source to **GitHub Actions** under **Settings → Pages**.
Run **CoDCoop GitHub Pages** on the repository's default branch to publish the
site. The workflow is manual. New published stable releases appear on the
live website through GitHub's release links and API.

Unter **Settings → Pages** die Quelle **GitHub Actions** einstellen und
**CoDCoop GitHub Pages** auf dem Standardbranch ausführen. Der Workflow
veröffentlicht die Website. Neue veröffentlichte stabile Releases erscheinen
über die GitHub-Release-Links und die API automatisch auf der Seite.
