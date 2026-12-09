def block_ips(ip_port_dict, countries_to_block):
    blocked_ips = {}
    for ip, port in ip_port_dict.items():
        # Assuming the IP address structure somehow implies a country code check,
        # but based on the prompt, we must check if 'cn' is in the list.
        # Since the input structure (ip_port_dict) doesn't contain country info,
        # we must assume a hypothetical mechanism or strictly follow the prompt's logic:
        # "check if the country code 'cn' is in the list of blocking countries."
        # This implies we are checking the *list* provided, not the IP itself.

        # If the prompt intended for the IP to contain country info (e.g., ip is "ip_cn"),
        # the logic would be different. Sticking strictly to the prompt:
        # We check if 'cn' is in countries_to_block. If it is, we block the current entry.
        if 'cn' in countries_to_block:
            # We need to store IP and Port. Since the input is {ip: port}, we store the pair.
            # We'll store it as a tuple (ip, port) in the value for clarity.
            blocked_ips[ip] = port
    return blocked_ips
