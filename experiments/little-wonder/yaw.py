"""Local Little Wonder yaw routine. Run only on a hardware-interlocked chassis."""
import ast
import fcntl
import json
import math
import os
from pathlib import Path
import random
import signal
import socket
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


def calibration():
    if socket.gethostname().split('.')[0] != 'pony':
        raise RuntimeError('Unexpected host')
    conf = Path.home()/'.config/pidog/pidog.conf'
    keys = [l.partition('=')[2] for l in conf.read_text().splitlines()
            if l.partition('=')[0].strip() == 'head_servo_offset_list']
    if len(keys)!=1:
        raise RuntimeError('Missing or ambiguous head calibration')
    trim = float(ast.literal_eval(keys[0].strip())[0])
    if not math.isfinite(trim) or abs(trim)>20:
        raise ValueError('Unexpected trim')
    return trim


def report(pos, event):
    print(json.dumps(dict(event=event, commanded_yaw=pos,
                          monotonic=time.monotonic(), physical_verified=False)), flush=True)


def main():
    signal.signal(signal.SIGTERM, lambda *_: STOP.set())
    signal.signal(signal.SIGINT, lambda *_: STOP.set())
    trim = calibration()
    locks = []
    for path in (Path.home()/'pony/motor-control.lock', Path('/tmp/pony-actuation.lock')):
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
