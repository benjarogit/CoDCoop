# Play together in CoDCoop

[Installation](setup.md#installation) · [Start CoDCoop](setup.md#start-codcoop) · [Troubleshoot a join](#troubleshoot-a-join) · [Deutsch](connect.de.md)

## Choose your connection

| Where are you playing? | What the guest uses |
| --- | --- |
| On the same Wi-Fi or wired network | [Home network (LAN)](#on-the-same-home-network), e.g. `192.168.1.50:28960` |
| At different homes, using the guided launcher setup | [Tailscale IPv4](#over-tailscale), e.g. `100.64.10.20:28960` |
| At different homes, using Steam friends | [Steam invitation or Steam ID](#steam) |
| At different homes, with UDP forwarding on the host’s router | [Public IPv4](#direct-ip-over-the-internet), e.g. `203.0.113.42:28960` |

The addresses here are examples. Use the address of the player hosting your game.

## Host and join

Everyone needs the same CoDCoop release. For a new group, open the launcher and start the combined campaign. In 0.6.4, the launcher opens the host’s chapter of the combined CoDCoop campaign when you join by IP address. If it needs to reopen the game, the launcher shows the reason. Keep it open until the mission is ready.

In 0.6.4, **Connection method** selects the address and setup steps to show. In 0.6.3, the host uses the address rows already visible in the host view. The guest can match the host’s campaign under **Advanced launch options → Campaign variant**.

1. **Host:** Set **Play as** to **Host a game**, select a **Connection method** to share your address, then click **Start campaign**. When the game menu opens, select **Co-op** to see your lobby. If you opened the game directly through Steam, select **Host game** in that menu to begin hosting. You can also start or load a mission first and have friends join while you play.
2. **Guest:** In the launcher, choose **Join a game**, enter the host’s address under **Host address**, then click **Join campaign**. If the right campaign is already open, use **Co-op → Host IP → Join** in the game. For Steam invitations, follow the [Steam steps](#steam).
3. **If you meet in the lobby:** Wait until you see your friends in the lobby. The host goes back to the game menu and starts or loads a mission. Waiting players follow automatically.

When the launcher starts the join, it passes the address to the game. Enter the address in the in-game menu only if you choose to join from there. If you started the game from the CoDCoop Launcher, keep it open so the group can follow campaign changes. When both players can move in the same mission, the connection is ready.

<details>
<summary>Show examples from the 0.6.4 launcher</summary>

**Host.** Choose a **Connection method** and copy the address for your guest.

![CoDCoop launcher set to Host a game with the Connection method selector set to Home network and Start campaign](screenshots/coop-launcher-host-en.png)

**Guest.** Choose **Join a game**, paste the address including the port, then click **Join campaign**.

![CoDCoop launcher set to Join a game with the example address in Host address and Join campaign below](screenshots/coop-launcher-join-en.png)

</details>

![A teammate named Jäger in the United Offensive training mission](screenshots/coop-training.jpg)

*Two-player CoDCoop 0.6.4 test in United Offensive, seen from the guest's perspective.*

To hide the labels on your screen, turn off **Teammate names** in the game's **Co-op** menu.

## On the same home network

1. **Host:** Select **Home network** under **Connection method** and click **Copy** and share the address and port, such as `192.168.1.50:28960`.
2. **Guest:** Paste it into **Host address** and click **Join campaign**. Both computers must be on the same reachable network. Guest Wi-Fi may isolate devices.
3. If the guest times out, allow incoming **UDP 28960** on the host’s firewall. Router port forwarding is unnecessary for LAN play.

## Direct IP over the internet

1. **Host:** In your router, forward external **UDP 28960** to internal port **28960** on the computer running CoDCoop. If the router asks for an address, use the IP under **Home network (LAN)**, without the port.
2. Allow incoming **UDP 28960** in the host firewall if it blocks incoming traffic. On Windows, open `wf.msc` and choose **Inbound Rules → New Rule → Port → UDP**, enter `28960`, and allow the connection for the active network profile. On Linux with UFW, run `sudo ufw allow 28960/udp`. [Windows Firewall guide](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/configure) · [Ubuntu firewall guide](https://documentation.ubuntu.com/server/how-to/security/firewalls/)
3. Start hosting and load a mission. In the launcher, choose **Public IPv4 (port forwarding)** under **Connection method**, then click **Find and copy** and send the full address to your guest. If the router assigned a different external port, replace the copied port. For example, with external `3202` forwarded to internal `28960`, send `203.0.113.42:3202`.
4. **Guest:** From a different internet connection, select **Join a game**, paste the address into **Host address**, and click **Join campaign**. Only the host sets up port forwarding.

<details>
<summary>FRITZ!Box example and how to test reachability</summary>

- In the FRITZ!Box interface, select **Internet → Permit Access → Port Sharing**, choose the host computer, and add the UDP rule. Check the assigned external IPv4 port after saving. [FRITZ!Box guide](https://uk.fritz.com/service/knowledge-base/dok/FRITZ-Box-4040/893_Configuring-static-port-sharing-in-the-FRITZ-Box/)
- The launcher looks up the public address. To verify reachability, join the running mission from a different connection, for example from a second computer using a mobile hotspot.
- If the join times out, check the host's current LAN address, the forwarding rule and the host firewall. If your internet provider uses shared IPv4 (CGNAT or DS-Lite) and offers no incoming IPv4 port for the game, use [Steam](#steam) or [Tailscale](#over-tailscale). [Check your FRITZ!Box connection](https://uk.fritz.com/service/myfritz/faqs/what-is-myfritznet-and-how-can-i-use-it/dok2/3749_Checking-accessibility-of-the-FRITZ-Box-in-the-internet/)

</details>

## Steam

**Share a Steam address.** Sign in to Steam. In the CoDCoop Launcher under **Host a game**, select **Steam** under **Connection method** and click **Copy**. Send that address to the guest, who can paste it into **Host address**. The field also accepts a SteamID64 or a numeric Steam profile URL. If the launcher cannot detect your Steam account, follow Steam Support's instructions to find your SteamID64. [Steam Support](https://help.steampowered.com/en/faqs/view/2816-BE67-5B69-0FEC)

**Join with an invitation.**

1. Sign in to separate Steam accounts and add each other as friends. If Steam prompts for Spacewar, open `steam://install/480` while signed in and let Steam finish the installation.
2. **Host:** Enable the Steam overlay for the game entry and start that entry through Steam. Choose **Co-op → Host game** and load a mission. Open the overlay with **Shift+Tab**, select your friend and choose **Invite to Play**.
3. **Guest:** Open the same campaign with the CoDCoop Launcher before accepting the invitation. In Steam chat choose **Play Game**. If the entry appears in the game’s **Co-op** menu, you can also use **Join [name]**.

<details>
<summary>Set up the Steam entry for your campaign</summary>

In Steam, choose **Games → Add a Non-Steam Game to My Library → Browse** and select the executable in your installed game folder. For the CoDCoop campaign, use `CoDUOSP.exe` with `+set fs_game sp_improved +set coop_mainline 1` in **Properties → Launch Options**. On Linux, the entry also needs Proton and the CoDCoop launch options for graphics and the mod DLL. [Set up Proton and Steam](linux.md#4-steam-friend-invites) · [Valve overlay documentation](https://partner.steamgames.com/doc/features/overlay)

</details>

If Steam opens a separate **Spacewar** setup dialog, start CoDCoop and accept the invite again. Seeing Spacewar in Steam means the game signed in to Steam. Check that both players enter the same mission.

The game limits displayed Steam names to 31 bytes in its legacy character set. It keeps supported letters such as **ä** and **ç** and skips unsupported characters. For your own name in the lobby and in a mission, CoDCoop uses your configured player name if nothing readable remains.

## Over Tailscale

Use Tailscale to play from different networks without router port forwarding. As host, select **Tailscale (different networks)** under **Connection method**. As a guest, open **Play over Tailscale**.

### Both players set up Tailscale

1. If Tailscale is missing, click **Install Tailscale** and follow the official setup for your system.
2. If Tailscale is disconnected, click **Connect Tailscale**. On Windows and Linux, the launcher starts Tailscale and opens the sign-in page when needed. If Linux asks for administrator access, confirm the desktop prompt. If the prompt is unavailable, run `sudo tailscale up` in a terminal. Once connected, return to CoDCoop. [Windows setup](https://tailscale.com/docs/install/windows) · [Linux setup](https://tailscale.com/docs/install/linux)

![CoDCoop host view with Tailscale selected as the connection method and the Connect Tailscale button available](screenshots/coop-launcher-tailscale-en.png)

### Host shares the game address

1. Select **Host a game**. Use **Copy** in the **Tailscale** row to send your game address, for example `100.64.10.20:28960`.
2. If your guest uses a separate Tailscale account, click **Share device** in the Tailscale setup steps. CoDCoop opens the device page for the address shown in the launcher. Select **Share → Copy invite link → Copy share link**. Send each guest a separate link, or enable **Reusable link** for a link multiple guests can accept. Share links privately, then return to CoDCoop. Players who already have access can use the game address directly. [Tailscale device sharing](https://tailscale.com/docs/features/sharing)
3. Click **Start campaign** and load a mission.

### Guest accepts and joins

1. If the host sent a share link, click **Open invite link** in CoDCoop. Paste the link and accept the device share in your browser while signed into your own Tailscale account.
2. Paste the copied game address into **Host address** and click **Join campaign**. If your Tailscale app displays a different IPv4 for the shared host, use that address. CoDCoop uses UDP `28960` when you omit the port.

<details>
<summary>Check the Tailscale connection</summary>

A successful join using the Tailscale IPv4 with both devices on the home network confirms that CoDCoop works over Tailscale. To verify play across two internet connections, repeat the test with a guest using their own connection or a mobile hotspot.

Run `tailscale ping 100.64.10.20`, substituting the actual host address and leaving off the game port. If Tailscale responds but the game times out, check that the game is hosting and that the host firewall allows UDP 28960. If you use custom Tailscale access rules, check that they allow your guests to reach that game port. During play, `tailscale status` shows whether the route is direct, via a DERP relay, or via a peer relay. Relay connections may add latency. [Tailscale connection types](https://tailscale.com/docs/reference/connection-types)

</details>

## Troubleshoot a join

- **Windows shows `WIN_IMPROPER_QUIT_TITLE` or `WIN_IMPROPER_QUIT_BODY`.** The game detected an unclean exit and is asking to start in safe mode. Choose **No** to start with your current settings if the game worked before. Choose **Yes** if the game failed to start with your current display settings. Safe mode can change graphics and sound settings. Choose **Cancel** to exit this start attempt.
- **“Campaign is not prepared.”** Close `CoDMP.exe` if you launched standard multiplayer. Open the CoDCoop Launcher, select the host’s campaign, and click **Check installation**. If it reports a missing file, run setup again.
- **“Starting the campaign” ends at the main menu.** For IP joins, check the address and port. If the campaign is already open, use **Co-op → Host IP → Join**. For Steam, keep CoDCoop open on both computers and accept the invite again.
- **The join times out.** Check that the host has opened a lobby or loaded a mission. For a public IP, check the router’s UDP rule and the host firewall. For Tailscale, try its ping check.
- **You still need help.** Save `codcoop.log` and, if present, `codcoop_join.log` from the folder containing `CoDSP.exe` on both computers. Include the CoDCoop release, campaign and connection method.

<details>
<summary>Open the console</summary>

Press **P** during a match if the key was free when the mod set up the binding. The original key below **Esc** (backtick/tilde on a US keyboard) also works in the menu. Enable **Console** in the game options if needed. To rebind **P**, enter `bind p coopconsole` in the console.

</details>

<details>
<summary>Connection test coverage for 0.6.3</summary>

The Steam-ID join was verified with two accounts, from a Windows VM to a Linux host over Steam Relay. The two machines used one physical internet connection. The release notes track the outstanding checks for the exact release build, including the overlay invitation, public IPv4 gameplay across two physical connections and gameplay in a live Tailscale network. [Release test notes](https://github.com/benjarogit/CoDCoop/releases/tag/v0.6.3)

</details>
