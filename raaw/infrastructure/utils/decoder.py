def byte_to_hex():
    pass

def bits_to_int():
    pass

def bits_to_bytes(bit_list):
    byte_list = []
    for i in range(0, len(bit_list), 8):
        byte = bit_list[i:i+8]
        byte_value = int(''.join(str(b) for b in reversed(byte)), 2)
        byte_list.append(byte_value)
    return byte_list