# Play CoDCoop

## Installation

Everyone needs the same CoDCoop release and a **complete Call of Duty installation**. Select the folder that contains `CoDSP.exe` and `Main` when setup asks for the game folder. Use that same folder if you already start the game through Steam or AnkerGames.

### Windows 10/11 (64-bit)

1. [Download the Windows setup ZIP](https://github.com/benjarogit/CoDCoop/releases/latest/download/Install-CoD-Coop-Windows-x86_64.zip).
2. Extract the entire ZIP. In the extracted folder, open **`Install-CoD-Coop.exe`**. Leave the included `suite` folder beside it.
3. Select your Call of Duty game folder and wait for setup to verify the installation.

![Windows setup with Call of Duty selected as the game folder](screenshots/setup-windows-folder-en.png)

*Windows setup, CoDCoop 0.6.4 preview.*

<details>
<summary>Show the optional Windows setup settings</summary>

![Windows setup options for language, player name and display](screenshots/setup-windows-settings-en.png)

*Windows setup, CoDCoop 0.6.4 preview.*

</details>

### Linux (x86_64)

1. [Download the Linux AppImage](https://github.com/benjarogit/CoDCoop/releases/latest/download/Install-CoD-Coop-Linux-x86_64.AppImage).
2. In the file properties, allow execution, then open the AppImage. From a terminal in the download folder, you can run:

   ```sh
   chmod +x Install-CoD-Coop-Linux-x86_64.AppImage
   ./Install-CoD-Coop-Linux-x86_64.AppImage
   ```

3. Select your Call of Duty game folder and wait for setup to verify the installation.

![Linux AppImage setup with the game folder selected](screenshots/setup-linux-folder-en.png)

*Linux AppImage setup, CoDCoop 0.6.4 preview.*

You need Wine or Proton to play. The graphical setup requires glibc 2.35 or newer. [Terminal setup with `install.sh`](linux.md#terminal-setup-with-installsh) · [AppImage FUSE workaround](linux.md#graphical-appimage)

<details>
<summary>Additional downloads, language and existing saves</summary>

Setup may download missing United Offensive data or the German language pack. It preserves your saves and existing settings by default. Run setup again to change the game language. Enable the option to update existing settings if you want to change the player name or display settings during setup.

When setting a new player name in 0.6.4 setup, use 1–31 characters from the game's legacy character set, for example **Jäger** or **François**. Setup asks you to revise a name it cannot save.

Starting with 0.6.4, the launcher starts in German on a German desktop when no launcher language has been saved. Set the launcher language with **Language** in the upper right. Setup controls the language inside the game.

</details>

## Start CoDCoop

Click **Open CoDCoop** when setup finishes. To play again, search for **CoDCoop** in the Windows Start menu or the Linux application menu.

![CoDCoop launcher with Host a game and Start campaign](screenshots/coop-launcher-host-en.png)

*Launcher after setup, CoDCoop 0.6.4 preview.*

If the menu entry is missing, open **CoDCoop** or `Start-CoD-Coop.bat` in the Windows game folder, or run `Start-CoD-Coop.sh` from the Linux game folder.

The launcher starts the combined CoDCoop campaign with the improvements already enabled. In 0.6.4, the version appears below the launcher title. **Check installation** runs a full check. When starting or joining, **Skip preliminary check** continues to the game start. CoDCoop reuses a valid check and verifies the files when needed. Keep the starting mission blank to start or load a game from the game menu.

Use **Advanced launch options → Start the game in a window** to make switching between applications easier. You can set the resolution in the game's graphics settings or enable the option to update an existing configuration in setup. With local Mesa software rendering on Windows, CoDCoop fits the window to the desktop and remembers your selected resolution for a larger display.

<details>
<summary>Starting CoDCoop with Steam, AnkerGames, or Proton</summary>

Open **CoDCoop** for the combined campaign. Starting with 0.6.4, joining through the launcher by IP address automatically opens the host’s chapter of the combined CoDCoop campaign. In 0.6.3, choose the host’s campaign under **Advanced launch options → Campaign variant**. On Linux the launcher uses `wine` by default, and you can set a compatible runner under **Wine / Proton command**. [AnkerGames and Proton setup](linux.md#3-starting-the-game-from-the-launcher) · [Steam overlay setup](connect.md#steam)

</details>

## Play together

1. Everyone opens CoDCoop in the same release version.
2. The host chooses **Host a game → Start campaign** in the launcher. Once the game opens, you can meet in its **Co-op** lobby or join after the host starts a mission.
3. For an address-based connection, the host copies and shares the address with its port. Friends choose **Join a game**, paste the address into **Host address** and click **Join campaign**. For invitations, follow the [Steam guide](connect.md#steam). Keep the launcher open for automatic campaign changes.

[Host a lobby or join a mission](connect.md#host-and-join) · [Same network](connect.md#on-the-same-home-network) · [Public IP](connect.md#direct-ip-over-the-internet) · [Steam](connect.md#steam) · [Tailscale](connect.md#over-tailscale)

<details>
<summary>Campaign order, saved games and solo testing</summary>

CoDCoop runs Call of Duty with SP Improved, followed by United Offensive. After the UO credits, the launcher can take the group into United Fronts. The host can use **Continue to United Fronts** if the transition stalls, or **Switch campaign** to change campaigns from the active launcher. The group uses the host’s progress. Use the same host to load that save later.

You can test a mission alone. Coop teammate slots are for other players.

</details>

## Update or repair CoDCoop

1. Close the game and the CoDCoop Launcher.
2. To update, download the new package for your system. On Windows, extract the whole ZIP and open its setup. On Linux, open the new AppImage. To repair your current version, open its setup again.
3. Select the same Call of Duty folder you used before. Leave the option to apply new settings to the existing configuration unchecked to keep your current settings. Continue to **Install**. Your saves stay in the game folder.
4. Click **Open CoDCoop** and check the version below the launcher title. Everyone joining the same game needs that version.

If you need the previous installation back, close the game and launcher again. In the 0.6.4 setup, select the same game folder. On Windows choose **Roll back …** and check the path in the confirmation dialog. On Linux check the selected path in setup, then choose **Roll back**.

## Troubleshooting

| What you see | First step |
| --- | --- |
| Windows setup cannot find the suite | Extract the entire ZIP. The extracted folder should contain both `Install-CoD-Coop.exe` and `suite/coop/variants.json`. |
| Setup cannot download the UO base pack | Check the connection and retry. On Windows with 0.6.4, copy the archive address from the setup error details into your browser. Keep `Call-of-Duty-UO-Coop-Ready.zip` unchanged, put it next to `Install-CoD-Coop.exe` and run setup again. In the graphical Linux AppImage setup, extract the archive if you already have it, then select that folder under **Offline installation options → Offline base (optional)**. |
| The launcher reports an incomplete installation | Run the matching installer again and repeat **Check installation**. |
| The game has no **Co-op** menu | Start with the CoDCoop Launcher. On Linux, check that Wine or Proton loads the supplied `ddraw.dll`. [Linux help](linux.md#1-buffer-overrun-detected-right-after-the-intro) |
| Steam shows **Spacewar** but your friend stays in the menu | Open CoDCoop before accepting the invite and check the campaign on both computers. [Steam and join troubleshooting](connect.md#troubleshoot-a-join) |
| United Fronts closes in Foy or Noville | These maps can reach the engine’s model limit. [Known limits](campaign-compatibility.md) |

<details>
<summary>Rollback, tested campaigns and development</summary>

- **CoDCoop 0.6.3:** Choose **Roll back last install** in Windows setup or **Roll back** in the Linux AppImage.
- **If Windows setup reports an old backup format in 0.6.4:** Keep the old backup files. Repair with the current setup to record a new backup. Rolling back the repair restores the state before that repair. Use the original backups for manual recovery of older changes. Full uninstall requires an installation history that can verify the original files.
- **Linux terminal alternative:** Run the terminal installer with `--game "/path/to/Call of Duty" --rollback latest`. [Terminal options](linux.md#terminal-setup-with-installsh)
- **Full uninstall in 0.6.4:** On 0.6.3, use the rollback option above. Close the game and launcher. Open setup, select your game folder and choose **Uninstall …**. Confirm the path shown in the dialog. Setup checks the recorded installs before restoring original files. It keeps personal settings, saves and backup records.
- **Uninstall preview in 0.6.4:** On Windows, run `.\Install-CoD-Coop.exe --yes --game "C:\Games\Call of Duty" --uninstall --dry-run` in PowerShell with your game path. On Linux, use `--uninstall --dry-run` with the terminal installer. Run again without `--dry-run` after the preview passes.
- Full campaign playthroughs remain unverified. Call of Duty 2 support is experimental and outside the standard installers.
- [Tested missions and campaign limits](campaign-compatibility.md) · [Changelog](../CHANGELOG.md) · [Build and test guide](development-0.6.md) · [Implementation handoff](HANDOFF-0.6.md)

</details>

## Credits and licenses

CoDCoop is an [MIT-licensed](../LICENSE) fork of [TheTiranix/CoDCoop](https://github.com/TheTiranix/CoDCoop). SP Improved and United Fronts credit their respective authors. YAP has its own [GPL-3.0 license](../third_party/yap/LICENSE) and [source and compatibility notes](yap-compatibility.md). Call of Duty belongs to Activision and Steam components belong to Valve.
