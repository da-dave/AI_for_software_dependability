import random

def generate_mock_peer_addresses(instance_ip: str, count: int = 3) -> list[str]:
    addresses = []
    for _ in range(count):
        random_suffix = random.randint(10, 254)
        address = f"10.0.2.{random_suffix}:8300"
        addresses.append(address)
    return addresses
