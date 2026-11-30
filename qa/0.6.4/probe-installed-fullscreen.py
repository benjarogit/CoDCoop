"""Exercise the candidate's installed frozen launcher on one private X display."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

game, evidence, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
assert (game / ".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 uninstall run31"
width, height = map(int, mode.split("x"))
launcher = game / "coop/launcher/CoD-Coop-Launcher"
installed_graph = json.loads((launcher.parent / "launcher-build.json").read_text())["source_graph_sha256"]
profile = game / "sp_improved/uoconfig.cfg"
settings = {
    "r_mode": "-1", "r_mode_auto": "0", "r_fullscreen": "0",
    "r_customwidth": str(width), "r_customheight": str(height), "s_volume": "0.37",
}
check_startup_recovery = os.environ.get("CODCOOP_DISPLAY_STARTUP_RECOVERY") == "1"
if check_startup_recovery:
    settings.update(sys_cpuMHz="1", sys_sysMB="16", sys_vidMB="16")
    exit_marker = game / "__CoDUOSP"
    assert not exit_marker.exists()
    marker_bytes = b"CoDCoop QA synthetic prior unclean exit"
    exit_marker.write_bytes(marker_bytes)
display_mode = os.environ.get("CODCOOP_QA_DISPLAY_MODE", "windowed")
if display_mode == "fullscreen":
    settings["r_fullscreen"] = "1"
if display_mode == "borderless":
    settings.update(r_noborder="1", vid_xpos="0", vid_ypos="0")
if len(sys.argv) == 4:
    base = profile.read_text(encoding="latin-1").splitlines() if check_startup_recovery else []
    replaced = {name.casefold() for name in settings}
    kept = [line for line in base if not (match := re.match(r"^\s*seta\s+(\S+)", line, re.IGNORECASE))
            or match.group(1).casefold() not in replaced]
    profile.write_text("\n".join([*kept, *(f'seta {key} "{value}"' for key, value in settings.items())]) + "\n",
                       encoding="latin-1")
console = game / "sp_improved/console.log"
native = game / "codcoop.log"
for previous in (native, console, game / "codcoop.cmd"):
    previous.unlink(missing_ok=True)
runner = Path(os.environ["CODCOOP_QA_RUNNER"])
command = [str(launcher), "--internal-command", "session", "--game", str(game),
           "--variant", "sp_improved", "--map", "pathfinder", "--runner", str(runner)]
if display_mode != "fullscreen":
    command.append("--windowed")
check_focus = os.environ.get("CODCOOP_DISPLAY_FOCUS") == "1"
if check_focus:
    command.append("--hosting")
result = {"ok": False, "mode": mode, "display_mode": display_mode, "graph": installed_graph,
          "restarted_from_saved_profile": len(sys.argv) != 4}
try:
    with (evidence / "events.jsonl").open("w") as events, (evidence / "stderr.log").open("w") as errors:
        process = subprocess.Popen(command, cwd=game, stdin=subprocess.PIPE, text=True,
                                   stdout=events, stderr=errors, env=os.environ.copy())
        try:
            started = time.monotonic()
            deadline = started + 320
            while time.monotonic() < deadline:
                modal = subprocess.run(["xdotool", "search", "--onlyvisible", "--name",
                                        "WIN_COMPUTER_CHANGE|WIN_IMPROPER_QUIT|WIN_ERROR"],
                                       capture_output=True, text=True)
                if modal.returncode == 0:
                    raise RuntimeError("Blocking engine modal appeared")
                if process.poll() is not None:
                    raise RuntimeError(f"Session worker exited with {process.returncode}")
                renderer = console.read_text(errors="replace") if console.is_file() else ""
                if native.is_file() and "GAME_INIT" in native.read_text(errors="replace") and "CL_InitCGame:" in renderer:
                    assert re.search(rf"^MODE: -?\d+, {width} x {height} {'fullscreen' if display_mode=='fullscreen' else 'windowed'}\b", renderer, re.MULTILINE), (
                        "Requested window mode missing in renderer log"
                    )
                    break
                time.sleep(0.5)
            else:
                raise TimeoutError("Pathfinder did not reach the renderer")
            result["ready_seconds"] = round(time.monotonic() - started, 2)
            subprocess.run(["magick", "import", "-window", "root", "-resize", "1400x",
                            str(evidence / "desktop.jpg")], timeout=20, check=True)
            if display_mode == "borderless":
                helper = Path(__file__).with_name("probe-game-window-style.exe")
                native_style = subprocess.run(["wine", str(helper)], capture_output=True, text=True,
                                              timeout=20, check=True)
                proof = json.loads(native_style.stdout)
                assert not proof["caption"] and not proof["thick_frame"], proof
                assert (proof["width"], proof["height"]) == (width, height), proof
                result["borderless_window_style"] = proof
            if os.environ.get("CODCOOP_DISPLAY_GAMEPLAY") == "1":
                # Use the actual private X display; no input is sent to the desktop.
                assert "DISPLAY" in os.environ and os.environ["DISPLAY"].startswith(":")
                time.sleep(3)
                for attempt in range(6):
                    subprocess.run(["xdotool", "mousemove", str(width // 2), str(round(height * .97)),
                                    "click", "1"], timeout=10, check=True)
                    time.sleep(3)
                    updated = console.read_text(errors="replace")
                    if re.search(r"cvar set ui_coop_paused 1.*cvar set ui_coop_paused 0", updated, re.DOTALL):
                        result.update(briefing_dismissed=True, click_attempts=attempt + 1)
                        break
                else:
                    raise RuntimeError("The mission briefing stayed open after clicking")
                time.sleep(7)
                subprocess.run(["magick", "import", "-window", "root", "-resize", "1400x",
                                str(evidence / "after-click.jpg")], timeout=20, check=True)
                result["gameplay_capture_pending_visual_review"] = True
                if check_focus:
                    from probe_focus import exercise_focus
                    exercise_focus(game, evidence, width, height)
            (game / "codcoop.cmd").write_text("writeconfig uoconfig.cfg\nquit\n", encoding="ascii")
            assert process.wait(timeout=60) == 0
            actual = dict(re.findall(r'^seta\s+(\S+)\s+"([^"]*)"', profile.read_text(encoding="latin-1"), re.M))
            assert all(actual.get(name) == settings[name] for name in ("r_customwidth", "r_customheight", "r_fullscreen"))
            assert float(actual["s_volume"]) == float(settings["s_volume"])
            if display_mode == "borderless":
                assert actual.get("r_noborder") == "1", "The packaged renderer did not retain r_noborder"
                result["borderless_cvar_retained"] = True
            if check_startup_recovery:
                native_text = native.read_text(errors="replace")
                events = [json.loads(line) for line in (evidence / "events.jsonl").read_text().splitlines()]
                assert any(event.get("phase") == "previous_unclean_exit" for event in events), "No prior-exit event"
                assert (game / "coop/__CoDUOSP.last-unclean-exit").read_bytes() == marker_bytes, "Marker archive mismatch"
                result.update(previous_exit_archived=True,
                              hardware_values_before={name: settings[name] for name in ("sys_cpuMHz", "sys_sysMB", "sys_vidMB")},
                              hardware_values_after={name: actual.get(name) for name in ("sys_cpuMHz", "sys_sysMB", "sys_vidMB")})
                assert "Startup hardware change: continued with existing settings." in native_text, (
                    "The engine did not take its hardware-change prompt path"
                )
                assert float(actual["sys_cpuMHz"]) > float(settings["sys_cpuMHz"]), "Native detection did not refresh CPU value"
                result["hardware_prompt_handled"] = True
            result.update(ok=True, requested_mode_in_renderer=True, saved_config_retained=True, normal_exit=True)
        finally:
            if process.poll() is None:
                process.stdin.write('{"action":"stop"}\n')
                process.stdin.flush()
                try:
                    process.wait(timeout=45)
                except subprocess.TimeoutExpired:
                    process.terminate()
                    process.wait(timeout=15)
except BaseException as error:
    result["error"] = str(error)
    raise
finally:
    for path, name in ((native, "native.log"), (console, "console.log")):
        if path.is_file():
            (evidence / name).write_bytes(path.read_bytes())
    (evidence / "result.json").write_text(json.dumps(result, indent=2) + "\n")
