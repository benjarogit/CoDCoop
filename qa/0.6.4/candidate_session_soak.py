"""Sample actual candidate game processes during a sustained local Co-op session."""
import json
from pathlib import Path
import subprocess
import time

from qa_coop import command, read_state
from qa_switch import wait_for


def game_process(folder, env):
    candidates = subprocess.check_output(['pgrep', '-x', '-i', 'CoDUOSP.exe'], text=True).split()
    expected_path = str(folder).replace('/', '\\').casefold().encode()
    expected_prefix = ('WINEPREFIX=' + env['WINEPREFIX']).encode()
    for value in candidates:
        proc = Path('/proc') / value
        try:
            if (expected_path in (proc / 'cmdline').read_bytes().lower() and
                    expected_prefix in (proc / 'environ').read_bytes().split(b'\0')):
                return proc
        except FileNotFoundError:
            continue
    raise RuntimeError(f'Could not identify actual game process for {folder.name}')


def process_sizes(proc):
    fields = {}
    for line in (proc / 'status').read_text().splitlines():
        name, _, value = line.partition(':')
        if name in ('VmRSS', 'RssAnon', 'VmSize', 'VmSwap'):
            fields[name] = int(value.split()[0])
    assert {'VmRSS', 'RssAnon', 'VmSize'} <= fields.keys()
    stat = (proc / 'stat').read_text().rsplit(')', 1)[1].split()
    fields['cpu_ticks'] = int(stat[11]) + int(stat[12])
    return fields


def observe_session(host, guest, host_env, guest_env, peers, evidence):
    """Record resource and liveness samples for 45 minutes in Training."""
    processes = {'host': game_process(host, host_env), 'guest': game_process(guest, guest_env)}
    updates = 0
    start = time.monotonic()
    next_input = start + 30

    def pair():
        left, right = read_state(host), read_state(guest)
        if (left and right and left.get('map') == right.get('map') == 'training'
                and left.get('role') == 1 and right.get('joined') and right.get('slot')):
            return left, right
        return None

    samples = []
    end = start + 2700
    with (evidence / 'samples.jsonl').open('w') as output:
        while True:
            now = time.monotonic()
            if now >= next_input and now < end:
                for folder, joiner in ((host, False), (guest, True)):
                    command(folder, '+left', joiner=joiner)
                time.sleep(.35)
                for folder, joiner in ((host, False), (guest, True)):
                    command(folder, '-left', joiner=joiner)
                updates += 1
                next_input += 60
            left, right = wait_for(pair, peers, 10, 'soak peers in active Training')
            row = {'seconds': round(time.monotonic() - start, 2),
                   'host_server_time': left['server_time'], 'guest_snapshot_time': right['snapshot_time'],
                   'guest_slot': right['slot'],
                   **{role: process_sizes(proc) for role, proc in processes.items()}}
            if samples:
                assert row['host_server_time'] > samples[-1]['host_server_time'], row
                assert row['guest_snapshot_time'] > samples[-1]['guest_snapshot_time'], row
                assert row['guest_slot'] == samples[0]['guest_slot'], row
            samples.append(row)
            output.write(json.dumps(row) + '\n')
            output.flush()
            if now >= end:
                break
            time.sleep(min(10, max(0, end - time.monotonic())))
    return {'scope': 'two Xvfb/Wine players in a single local Training mission',
            'seconds': samples[-1]['seconds'], 'sample_count': len(samples), 'input_pulses': updates,
            'game_pids': {role: int(proc.name) for role, proc in processes.items()},
            'resource_summary_kib': {role: {name: {'start': samples[0][role][name],
                                                   'end': samples[-1][role][name],
                                                   'peak': max(row[role][name] for row in samples)}
                                             for name in ('VmRSS', 'RssAnon', 'VmSize')}
                                     for role in processes}}
