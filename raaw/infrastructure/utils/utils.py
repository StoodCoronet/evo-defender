import snap7
from snap7.util import set_bool, get_bool

def connect_to_plc(ip='192.168.0.100', rack=0, slot=1, verbose=True):
    """
    Establish a connection to the PLC.

    Parameters:
    ip (str): IP address of the PLC.
    rack (int): Rack number of the PLC.
    slot (int): Slot number of the PLC.

    Returns:
    snap7.client.Client: The connected Snap7 client object.
    """
    client = snap7.client.Client()
    client.connect(ip, rack, slot)
    if verbose:
        print(f"Connection Status: {client.get_connected()}")
    return client

def get_bit_from_byte(byte, bit_position):
    """
    Get the value of a specific bit in a byte.

    Parameters:
    byte (int): Target byte (0-255).
    bit_position (int): Target bit position (0-7).

    Returns:
    int: The value of the bit at the specified position (0 or 1).
    """
    if bit_position < 0 or bit_position > 7:
        raise ValueError("Bit position must be between 0 and 7")
    if byte < 0 or byte > 255:
        raise ValueError("Byte must be between 0 and 255")

    return (byte >> bit_position) & 0x01

def set_bit_in_byte(byte, bit_position, target_bit):
    """
    Change a specific bit in a byte.

    Parameters:
    byte (int): Target byte (0-255).
    bit_position (int): Target bit position (0-7).
    target_bit (int): New bit value (0 or 1).

    Returns:
    int: Modified byte.
    """
    if bit_position < 0 or bit_position > 7:
        raise ValueError("Bit position must be between 0 and 7")
    if target_bit != 0 and target_bit != 1:
        raise ValueError("Bit value must be 0 or 1")

    mask = 1 << bit_position  # Create a mask
    byte &= ~mask  # Clear the target bit
    if target_bit:
        byte |= mask  # Set the bit if target_bit is 1

    return byte

def set_dbx_bit(client, db_number, start_byte, bit_index, value):
    """
    Set a specific bit in a data block.

    Parameters:
    client (snap7.client.Client): The Snap7 client object for PLC connection.
    db_number (int): The data block number.
    start_byte (int): The starting byte address within the data block.
    bit_index (int): The bit position within the byte (0-7).
    value (bool): The value to set the bit to (True or False).

    Returns:
    None
    """
    data = client.db_read(db_number, start_byte, 1)
    set_bool(data, 0, bit_index, value)
    client.db_write(db_number, start_byte, data)

def get_dbx_bit(client, db_number, start_byte, bit_index):
    """
    Get the value of a specific bit in a data block.

    Parameters:
    client (snap7.client.Client): The Snap7 client object for PLC connection.
    db_number (int): The data block number.
    start_byte (int): The starting byte address within the data block.
    bit_index (int): The bit position within the byte (0-7).

    Returns:
    bool: The value of the bit at the specified position (True or False).
    """
    data = client.db_read(db_number, start_byte, 1)
    return get_bool(data, 0, bit_index)
