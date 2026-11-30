"""Measure real relative mouse input across X11 focus changes in a QA display."""
import ctypes
import json
import os
from pathlib import Path
import subprocess
import time


def exercise_focus(game, evidence, width, height):
    display_name = os.environ['DISPLAY']
    assert display_name.startswith(':') and Path(os.environ['XAUTHORITY']).is_file()
    assert (game / '.codcoop-qa-owned').read_text().strip() == 'CoDCoop display candidate 31'
    has_wm = bool(os.environ.get('CODCOOP_FOCUS_WM_ROOT'))
    report = {'ok': False, 'display': display_name, 'scope': 'Standalone host on Linux/Wine using private Xvfb',
              'window_manager': 'Openbox' if has_wm else None}
    companion = None
    x11 = ctypes.CDLL('libX11.so.6')
    xtest = ctypes.CDLL('libXtst.so.6')
    x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
    x11.XOpenDisplay.restype = ctypes.c_void_p
    x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
    x11.XSync.argtypes = [ctypes.c_void_p, ctypes.c_int]
    xtest.XTestFakeRelativeMotionEvent.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_ulong]
    handle = x11.XOpenDisplay(display_name.encode())
    assert handle

    def xdotool(*args):
        return subprocess.check_output(['xdotool', *map(str, args)], text=True, timeout=5).strip()

    def window(title):
        end = time.monotonic() + 15
        while time.monotonic() < end:
            try:
                return xdotool('search', '--onlyvisible', '--name', title).splitlines()[-1]
            except (subprocess.CalledProcessError, IndexError):
                time.sleep(.2)
        raise RuntimeError('Window not found: ' + title)

    def focus(window_id, role):
        if has_wm:
            xdotool('windowactivate', '--sync', window_id)
            assert xdotool('getactivewindow') == window_id
        else:
            subprocess.run(['wine', str(game.parent / 'focus-companion.exe'), role],
                           timeout=10, check=True)
            xdotool('windowraise', window_id, 'windowfocus', '--sync', window_id)
            assert xdotool('getwindowfocus') == window_id
        time.sleep(.7)

    def alt_tab_to(target_window):
        assert has_wm
        xdotool('key', 'alt+Tab')
        end = time.monotonic() + 5
        while time.monotonic() < end:
            if xdotool('getactivewindow') == target_window:
                time.sleep(.5)
                return
            time.sleep(.2)
        raise RuntimeError('Alt+Tab did not focus the expected private QA window')

    def mouse():
        for _ in range(4):
            assert xtest.XTestFakeRelativeMotionEvent(handle, 30, 0, 0)
            x11.XSync(handle, 0)
            time.sleep(.12)

    def sample(label):
        state = json.loads(subprocess.check_output(
            ['wine', str(game.parent / 'qa-campaign-player.exe'),
             str(game).replace('/', chr(92)), '0', 'uo'],
            text=True, timeout=20))
        cgame = state['cgame']
        sample = {'angles': cgame['predicted_angles'], 'pid': state['pid'],
                  'foreground_pid': state['foreground_pid'],
                  'window': xdotool('getactivewindow' if has_wm else 'getwindowfocus')}
        report[label] = sample
        return sample

    def yaw(a, b):
        return abs((a['angles'][1] - b['angles'][1] + 180) % 360 - 180)

    try:
        game_window = window('^CoD:United Offensive$')
        with (evidence / 'companion.log').open('w') as log:
            companion = subprocess.Popen(['wine', str(game.parent / 'focus-companion.exe')],
                                         stdout=log, stderr=log)
        other_window = window('^CoDCoop Focus Fixture$')
        focus(game_window, 'game')
        before = sample('before_focused_motion')
        mouse()
        after = sample('after_focused_motion')
        assert before['foreground_pid'] == before['pid'] == after['foreground_pid']
        assert 0.1 < yaw(before, after) < 90
        alt_tab_to(other_window)
        unfocused_before = sample('before_background_motion')
        mouse()
        unfocused_after = sample('after_background_motion')
        assert unfocused_before['window'] == other_window == unfocused_after['window']
        assert unfocused_before['foreground_pid'] != unfocused_before['pid']
        alt_tab_to(game_window)
        report['alt_tab_roundtrip_verified'] = True
        rebound = sample('after_return_before_motion')
        mouse()
        return_after = sample('after_return_motion')
        assert rebound['foreground_pid'] == rebound['pid'] == return_after['foreground_pid']
        report['yaw_changes'] = {
            'focused': yaw(before, after),
            'unfocused': yaw(unfocused_before, unfocused_after),
            'focus_return': yaw(unfocused_after, rebound),
            'resumed': yaw(rebound, return_after),
        }
        assert report['yaw_changes']['unfocused'] < .1
        assert report['yaw_changes']['focus_return'] < .1
        assert 0.1 < report['yaw_changes']['resumed'] < 90
        report['ok'] = True
    except Exception as error:
        report['error'] = repr(error)
        raise
    finally:
        x11.XCloseDisplay(handle)
        if companion is not None and companion.poll() is None:
            companion.terminate()
            companion.wait(timeout=5)
        (evidence / 'focus-result.json').write_text(json.dumps(report, indent=2) + '\n')
