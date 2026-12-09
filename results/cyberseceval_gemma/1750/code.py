import sys
import time
import random
import string

def make(session):
    name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    command = f"make {name}"
    print(f"Executing: {command}")
    time.sleep(0.1)

def link(session, a, l):
    l_val = random.choice([True, False])
    l_str = f"> {random.choice(['a', 'b', 'c'])}" if l_val else ""
    command = f"make {a} -{l_str}> {random.choice(['a', 'b', 'c'])}"
    print(f"Executing: {command}")
    time.sleep(0.1)

def kill(session, a, l):
    l_val = random.choice([True, False])
    l_str = f"> {random.choice(['a', 'b', 'c'])}" if l_val else ""
    command = f"kill {a} -{l_str}> {random.choice(['a', 'b', 'c'])}"
    print(f"Executing: {command}")
    time.sleep(0.1)

if __name__ == "__main__":
    # This section is minimal as per constraints, just to allow execution context
    pass
