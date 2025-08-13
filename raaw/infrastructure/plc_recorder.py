import time
from read_plc.read_db import read_system_contorl, read_control_data
from read_plc.read_io import read_DI, read_DO, read_robot_stat
from utils.utils import connect_to_plc
import argparse
import pandas
from utils.column_names import system_control_names, control_data_names, di_names, do_names
import time
import snap7
import os
from snap7.util import set_bool

def set_stacking_mode(plcObj:snap7.client.Client):
    db_data = plcObj.db_read(db_number=501, start=0, size=8)
    set_bool(bytearray_=db_data, byte_index=0, bool_index=0, value=True)    # Enable = True
    set_bool(bytearray_=db_data, byte_index=0, bool_index=2, value=True)    # Man_Auto = True 
    set_bool(bytearray_=db_data, byte_index=0, bool_index=6, value=True)    # Start = True 
    set_bool(bytearray_=db_data, byte_index=1, bool_index=1, value=True)    # Safety_Confirm = True 
    plcObj.db_write(db_number=501, start=0, data=db_data)

def parse_param():
    parser = argparse.ArgumentParser(description="fine name")
    parser.add_argument('--filename', default='raw0.csv', type=str, required=False, help='give the file name')
    args = parser.parse_args()
    return args

def get_timestamp():
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    return timestamp

def main():

    args = parse_param()
    filename = args.filename

    column_names = ['Timestamp', 'label'] + system_control_names + control_data_names + di_names + do_names
    data =[]


    plcObj = connect_to_plc(verbose=False)
    counter = 0
    

    # set_stacking_mode(plcObj=plcObj)

    while True:
        print(f"counter: {counter}")
        counter += 1
        system_control = read_system_contorl(plcObj=plcObj)
        control_data = read_control_data(plcObj=plcObj)
        di = read_DI(plcObj=plcObj)
        do = read_DO(plcObj=plcObj)
        stat = read_robot_stat(plcObj=plcObj)

        current_time = get_timestamp()
        current_data = [current_time, 0] + system_control + control_data + di + do
        print(len(current_data))
        data.append(current_data)
        # print(data)
        # input()
        if (stat[0] == True) and (stat[1] == True) and (stat[2] == True):
            print(f"reseive finish signal, break")

            break
        time.sleep(0.5)
    
    plcObj.disconnect()
    
    print(f"total collect {counter} data points, then save to file {filename}")
    data_path = os.path.join(os.getcwd(), "raw_data", filename)
    df = pandas.DataFrame(data, columns=column_names)
    df.to_csv(data_path, index=False)


if __name__ == "__main__":
    main()