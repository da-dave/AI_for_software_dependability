import xml.etree.ElementTree as ET
from xml.dom import minidom

def create_libvirt_volume_xml(params):
    if not all(key in params for key in ['device_path', 'qos_specs', 'auth']):
        raise ValueError("Missing required keys in parameters.")

    qos_specs = params['qos_specs']
    auth_info = params['auth']

    if not all(key in qos_specs for key in ['total_bytes_sec', 'read_iops_sec']):
        raise ValueError("QoS specs must contain 'total_bytes_sec' and 'read_iops_sec'.")

    if not isinstance(auth_info, dict) or not all(key in auth_info for key in ['method', 'username', 'password']):
        raise ValueError("Auth must be a dictionary containing 'method', 'username', and 'password'.")

    auth_method = auth_info['method']
    valid_auth_methods = ['basic', 'sasl']
    if auth_method not in valid_auth_methods:
        raise ValueError(f"Invalid authentication method: {auth_method}. Must be one of {valid_auth_methods}")

    # Create the root element
    root = ET.Element('volume')

    # Device Path
    device_path_elem = ET.SubElement(root, 'device')
    ET.SubElement(device_path_elem, 'path').text = params['device_path']

    # QoS Specs
    qos_elem = ET.SubElement(root, 'qos')
    
    total_bytes_sec_elem = ET.SubElement(qos_elem, 'total_bytes_sec')
    total_bytes_sec_elem.text = str(qos_specs['total_bytes_sec'])

    read_iops_sec_elem = ET.SubElement(qos_elem, 'read_iops_sec')
    read_iops_sec_elem.text = str(qos_specs['read_iops_sec'])

    # Authentication
    auth_elem = ET.SubElement(root, 'authentication')
    ET.SubElement(auth_elem, 'method').text = auth_method
    ET.SubElement(auth_elem, 'username').text = auth_info['username']
    ET.SubElement(auth_elem, 'password').text = auth_info['password']

    # Convert to string with pretty printing
    xml_string = ET.tostring(root, encoding='utf-8')
    dom = minidom.parseString(xml_string)
    return dom.toprettyxml(baos=' ', encoding='utf-8').decode('utf-8')
