#!/usr/bin/env python3
"""Local read-only capacity receipt. No network, serial numbers, sensors other than thermal, or uploads."""
from pathlib import Path
import json,os,platform

def read(path):
    try:return Path(path).read_text().strip()
    except OSError:return None

model=read('/proc/device-tree/model')
if model:model=model.rstrip('\0')
mem=read('/proc/meminfo')
temp=read('/sys/class/thermal/thermal_zone0/temp')
print(json.dumps({"board_model":model,"architecture":platform.machine(),"kernel":platform.release(),
                  "logical_cpus":os.cpu_count(),"mem_total":next((l.split(':',1)[1].strip() for l in (mem or '').splitlines() if l.startswith('MemTotal:')),None),
                  "thermal_zone0_millidegrees":int(temp) if temp and temp.isdigit() else None,
                  "network_access":False,"note":"Capacity only; not proof of target timing or board revision."},indent=2))
