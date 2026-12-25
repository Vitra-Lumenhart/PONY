"""Local Little Wonder yaw routine. Run only on a hardware-interlocked chassis."""
import ast
import json
import os
from pathlib import Path
import random
import signal
import threading
import time

STOP = threading.Event()
ANGLES = (-4, -2, 0, 2, 4)


def next_angle(current, rng=random):
    return rng.choice([x for x in ANGLES if x != current and abs(x-current)<=4])


def travel(servo, trim, start, end, wait, stopping):
    if start not in range(-4, 5) or end not in ANGLES:
        raise ValueError('yaw envelope')
    while start != end and not stopping():
        start += 1 if start < end else -1
        servo.angle(trim+start)
        wait(.16)
    return start


def resolve(text, previous=None):
    values = set()
    found = False
    for line in text.splitlines():
        key, _, raw = line.partition('=')
        key = key.strip().lower()
        if not key.startswith('head_servo_offset'):
            continue
        found = True
        if key != 'head_servo_offset_list':
            continue
        try:
            row = ast.literal_eval(raw.strip())
            if not isinstance(row, (list, tuple)) or len(row)!=3:
                continue
            value = row[0]
            if type(value) in (int, float) and -20 <= value <= 20:
                values.add(float(value))
        except (SyntaxError, ValueError, RecursionError):
            continue
    if len(values)==1:
        return values.pop(), 'saved yaw'
    if type(previous) in (int,float) and -20 <= previous <= 20:
        if not values or previous in values:
            return float(previous), 'restored local yaw'
    if not found and text.strip():
        return 0., 'vendor default (unmeasured)'
    raise ValueError('No unambiguous yaw reference')


def parse_trim(text):
    return resolve(text)[0]


def calibration():
    conf = Path.home()/'.config/pidog/pidog.conf'
    cache = Path.home()/'.local/state/little-wonder/trim.json'
    cache.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    machine = Path('/etc/machine-id').read_text().strip()
    previous = None
    try:
        old = json.loads(cache.read_text())
        if machine and isinstance(old,dict) and old.get('machine')==machine:
            previous = old.get('p4')
    except (OSError,ValueError):
        pass
    trim, source = resolve(conf.read_text(encoding='utf-8-sig'),previous)
    if source=='saved yaw' and machine and previous!=trim:
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w',dir=cache.parent,delete=False) as tmp:
            json.dump(dict(machine=machine,p4=trim),tmp)
        os.replace(tmp.name,cache)
    print('P4',source,trim,flush=True)
    return trim


def report(pos, event):
    print(json.dumps(dict(event=event, commanded_yaw=pos,
                          monotonic=time.monotonic(), physical_verified=False)), flush=True)


def main():
    signal.signal(signal.SIGTERM, lambda *_: STOP.set())
    signal.signal(signal.SIGINT, lambda *_: STOP.set())
    import fcntl
    if not Path("/proc/device-tree/model").exists() or b"Raspberry Pi" not in Path("/proc/device-tree/model").read_bytes():
        raise RuntimeError("Hardware mode requires a Raspberry Pi")
    while True:
        try:
            trim = calibration()
            break
        except (ValueError,OSError) as err:
            print('CALIBRATION WAIT |',err,'| retry in 15s',flush=True)
            if STOP.wait(15):
                return
    locks = []
    for path in (Path.home()/'.local/state/little-wonder/motor.lock', Path('/tmp/pony-actuation.lock')):
        fd = os.open(path, os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX|fcntl.LOCK_NB)
        locks.append(fd)
    from robot_hat import Servo
    yaw = Servo(4)
    pos = 0
    yaw.angle(trim)
    report(pos,'center')
    first = iter((4,0,-4,0))
    delay = 2
    while not STOP.wait(delay):
        target = next(first, None)
        if target is None:
            target = next_angle(pos)
        pos = travel(yaw,trim,pos,target,STOP.wait,STOP.is_set)
        report(pos,'look')
        delay = random.uniform(3,10)
    pos = travel(yaw,trim,pos,0,time.sleep,lambda:False)
    report(pos,'park')


if __name__ == '__main__':
    main()
