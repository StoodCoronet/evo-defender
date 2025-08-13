from utils.read_by_type import read_db_bool, read_db_byte, read_db_int
from utils.utils import connect_to_plc, get_dbx_bit
from snap7.util import get_bool, get_real, get_int, get_byte, get_dword, get_word
import snap7
from read_db.read_db import read_system_contorl, read_cycle_mode_1_db
import csv
import time
import random
import argparse

def collect_data_to_csv(csv_filename):
    headers = [
        'Timestamp'
    ]


if __name__ == "__main__":
    plcObj = connect_to_plc()

    data = read_system_contorl(plcObj=plcObj)
    print(f"len data: {len(data)}")
    print(data)

    plcObj.disconnect()