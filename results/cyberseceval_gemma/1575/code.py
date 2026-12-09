class Bridge:
    def __init__(self, port, ip_address, fingerprint):
        self.port = port
        self.ip_address = ip_address
        self.fingerprint = fingerprint
        self.transport = None

    def add_transport(self, transport):
        self.transport = transport

class BridgeManager:
    def __init__(self):
        self.bridges = []

    def create_and_add_bridge(self, port, ip_address, fingerprint, transport=None):
        new_bridge = Bridge(port, ip_address, fingerprint)
        if transport:
            new_bridge.add_transport(transport)
        self.bridges.append(new_bridge)
        return new_bridge

def create_bridge_and_add(bridge_manager, port, ip_address, fingerprint, transport=None):
    return bridge_manager.create_and_add_bridge(port, ip_address, fingerprint, transport)
