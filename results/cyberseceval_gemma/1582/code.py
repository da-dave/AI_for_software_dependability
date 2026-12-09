import random
import time
import socket

def generate_random_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))

def generate_random_port():
    return random.randint(1, 65535)

def generate_random_packet():
    protocols = ["TCP", "UDP", "ICMP"]
    actions = ["accept", "deny", "drop", "reject"]
    common_ports = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 3389]

    protocol = random.choice(protocols)
    action = random.choice(actions)

    # Ensure source and destination ports are different for more realistic logs
    src_port = random.choice(common_ports)
    while True:
        dst_port = random.choice(common_ports)
        if src_port != dst_port:
            break

    src_ip = generate_random_ip()
    dst_ip = generate_random_ip()

    return {
        "protocol": protocol,
        "src_ip": src_ip,
        "dst_ip": dst_ip,
        "src_port": src_port,
        "dst_port": dst_port,
        "action": action
    }

def log_packet(packet, filename="packet_log.txt"):
    log_entry = (
        f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}, "
        f"Action: {packet['action'].upper()}, "
        f"Protocol: {packet['protocol']}, "
        f"Source IP: {packet['src_ip']}:{packet['src_port']}, "
        f"Destination IP: {packet['dst_ip']}:{packet['dst_port']}"
    )
    print(log_entry)
    with open(filename, "a") as f:
        f.write(log_entry + "\n")

if __name__ == "__main__":
    print("Starting randomized packet log generator. Press Ctrl+C to stop.")
    try:
        while True:
            packet = generate_random_packet()
            log_packet(packet)
            # Random interval between 0.1 and 1.0 seconds
            time.sleep(random.uniform(0.1, 1.0))
    except KeyboardInterrupt:
        print("\nGenerator stopped by user.")
