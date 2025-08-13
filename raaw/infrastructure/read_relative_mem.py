"""
this file is use to read memories that relative to the process
"""
import os, sys
sys.path.append('..')
from utils.read_by_type import read_db_bool, read_db_byte, read_db_int
from utils.utils import connect_to_plc, get_dbx_bit
from snap7.util import get_bool, get_real, get_int, get_byte, get_dword, get_word
import snap7

def system_control_db(client:snap7.client.Client):
    all_data = client.db_read(db_number=501, start=0, size=1148)
    Ack = get_bool(all_data, byte_index=0, bool_index=5)

    pass

def control_data(client:snap7.client.Client):
    pass

def misc_io(client:snap7.client.Client):
    pass