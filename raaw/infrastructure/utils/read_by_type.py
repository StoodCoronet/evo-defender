import os, sys
sys.path.append('..')
from utils.utils import get_dbx_bit
from utils.decoder import bits_to_bytes
from snap7.util import get_bool, get_real, get_int, get_byte, get_dword

def read_db_bool(client, db_number, start_byte, bit_index):
    data = client.db_read(db_number, start_byte, 1)
    data = get_bool(data, byte_index=0, bool_index=bit_index)
    return data

def read_db_byte(client, db_number, start_byte):
    data = client.db_read(db_number, start_byte, 1)
    data = get_byte(data, byte_index=0)
    return data

def read_db_int(client, db_number, start_byte):
    data = client.db_read(db_number, start_byte, 2)
    value = get_int(data, 0)
    return value