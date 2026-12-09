import random

def generate_sorted_ports_string():
    random_ports = [random.randint(1, 65535) for _ in range(10)]
    sorted_ports = sorted(random_ports, reverse=True)
    return ",".join(map(str, sorted_ports))
