"""Check a real save and reload with both owners in the installed campaign."""
import hashlib
import json
import math
from pathlib import Path
import time

from qa_coop import command, read_state
from qa_switch import wait_for


def check_checkpoint(host, guest, slot, peers, evidence):
    report = {'scope': 'installed UO Training checkpoint with two local Linux/Wine peers',
              'movement': [], 'passed': False}
    save = host / 'uo/save/qa_paired_checkpoint.svg'
    owners = Path(str(save) + '.coopowners')
    assert not save.exists() and not owners.exists()

    def sample():
        left = read_state(host) or {}
        right = read_state(guest) or {}
        players = left.get('players', [])
        if (left.get('map') == right.get('map') == 'training'
                and right.get('joined') and right.get('slot') == slot
                and len(players) > slot and players[slot].get('active')):
            return {'generation': left['world_wire']['generation'],
                    'host_time': left['server_time'], 'guest_time': right['snapshot_time'],
                    'owners': [players[0], players[slot]]}
        return None

    def wait(predicate, description, timeout=25):
        def matching():
            value = sample()
            return value if value and predicate(value) else None
        return wait_for(matching, peers, timeout, description)

    def pulse(role, actions):
        folder = (host, guest)[role]
        before = wait(lambda _: True, 'two owners before movement')
        for action in actions:
            command(folder, '+' + action, joiner=bool(role))
            try:
                time.sleep(.48)
            finally:
                command(folder, '-' + action, joiner=bool(role))
            time.sleep(.24)
        after = wait(lambda value: value['owners'][role]['command_time']
                     > before['owners'][role]['command_time'],
                     'moving owner command acknowledged')
        distance = math.dist(before['owners'][role]['position'], after['owners'][role]['position'])
        report['movement'].append({'slot': after['owners'][role]['slot'],
                                   'actions': list(actions), 'distance': distance})
        assert distance > 12, report['movement'][-1]
        return after

    try:
        baseline = wait(lambda value: all(
            owner['health'] > 100 and owner['pm_type'] == 0
            and not owner['linked'] and not owner['downed'] for owner in value['owners']),
            'two healthy standing owners')
        initial_health = baseline['owners'][1]['health']
        wait(lambda value: value['host_time'] >= baseline['host_time'] + 4000,
             'the 3-second join protection expired')
        command(host, f'coopgod {slot} 0\ncoopkill {slot} 50')
        saved = wait(lambda value: value['owners'][1]['health'] == initial_health - 50,
                     'remote owner health before save')
        assert saved['owners'][0]['health'] == baseline['owners'][0]['health']
        assert math.dist(saved['owners'][0]['position'], saved['owners'][1]['position']) > 24
        report['before_save'] = saved
        command(host, 'savegame qa_paired_checkpoint')
        wait_for(lambda: save.is_file() and save.stat().st_size > 1024
                 and owners.is_file() and owners.stat().st_size > 0,
                 peers, 30, 'checkpoint save and owner sidecar')
        report['checkpoint_files'] = {
            path.name: {'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                        'size': path.stat().st_size} for path in (save, owners)
        }
        pulse(0, ('back',))
        pulse(1, ('back',))
        command(host, f'coopkill {slot} 10')
        changed = wait(lambda value: value['owners'][1]['health'] == initial_health - 60,
                       'remote owner health changed after save')
        for first, last in zip(saved['owners'], changed['owners']):
            assert math.dist(first['position'], last['position']) > 12
        report['changed_after_save'] = changed
        before_load = wait(lambda value: value['host_time'] >= saved['host_time'] + 4500,
                           'save and load clocks measurably separated')
        report['before_load'] = before_load
        command(host, 'loadgame qa_paired_checkpoint')

        def rolled_back_world():
            state = read_state(host) or {}
            generation = state.get('world_wire', {}).get('generation')
            host_time = state.get('server_time')
            if (generation not in (None, saved['generation']) and host_time is not None
                    and host_time < before_load['host_time'] - 1000):
                return {'generation': generation, 'host_time': host_time}
            return None

        world = wait_for(rolled_back_world, peers, 30, 'host world rewound during native load')
        report['world_rewound'] = world
        restored = wait(lambda value: value['generation'] == world['generation']
                        and all(owner['health'] == previous['health'] and
                                math.dist(owner['position'], previous['position']) <= 8
                                for owner, previous in zip(value['owners'], saved['owners'])),
                        'reloaded world and both owners restored', 90)
        assert restored['owners'][1]['slot'] == slot
        report['restored'] = restored
        pulse(0, ('back',))
        pulse(1, ('back',))
        report['passed'] = True
    finally:
        for folder, role in ((host, 'host'), (guest, 'guest')):
            for relative, label in (('codcoop.log', 'native.log'), ('uo/console.log', 'console.log')):
                log = folder / relative
                if log.is_file():
                    (evidence / f'{role}-{label}').write_bytes(log.read_bytes()[-512 * 1024:])
        if not report['passed']:
            report['last_snapshot'] = sample()
        (evidence / 'checkpoint.json').write_text(json.dumps(report, indent=2) + '\n')
