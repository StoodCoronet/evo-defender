"""
HOW TO USE:
python .\plc_recorder_with_attack.py --idx 0
"""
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
from snap7.util import set_bool, set_int, set_byte, set_real, set_word
from plc_recorder import set_stacking_mode, parse_param, get_timestamp
import json
from channels import POSITION_PARAMS
import numpy
import keyboard

def parse_param():
    parser = argparse.ArgumentParser(description="fine name")
    # parser.add_argument('--filename', default='raw0.csv', type=str, required=False, help='give the file name')
    parser.add_argument('--idx', default='0', type=str, required=False, help='give the index')
    args = parser.parse_args()
    return args

def apply_attack(attack_config, plcObj:snap7.client.Client):
    def attack(i, value, data):
        param = POSITION_PARAMS[i]
        index = param['index']
        if i == index:
            data_type = param['type']
            if data_type == 'bool':
                set_bool(bytearray_=data, byte_index=param['byte_index'], bool_index=param['bool_index'], value=value)
            elif data_type == 'int':
                set_int(bytearray_=data, byte_index=param['byte_index'], _int=value)
            elif data_type == 'byte':
                set_byte(bytearray_=data, byte_index=param['byte_index'], _int=value)
            elif data_type == 'real':
                set_real(bytearray_=data, byte_index=param['byte_index'], real=value)
            elif data_type == 'word':
                set_word(bytearray_=data, byte_index=param['byte_index'], _int=value)
        return data
        
    system_control = plcObj.db_read(db_number=501, start=0, size=1148)
    control_data = plcObj.db_read(db_number=50, start=0, size=248)
    di = plcObj.read_area(area=snap7.type.Areas.PE, 
                                db_number=0, 
                                start=0, 
                                size=5)
    do = plcObj.read_area(area=snap7.type.Areas.PA, 
                                db_number=0, 
                                start=0, 
                                size=5)
    for i, value in enumerate(attack_config):
        if i < 55:
            if value != -1:
                system_control = attack(i, value, system_control)
        elif i < 127:
            if value != -1:
                control_data = attack(i, value, control_data)
        elif i < 148:
            if value != -1:
                di = attack(i, value, di)
        else:
            if value != -1:
                do = attack(i, value, do)
    plcObj.db_write(db_number=501, start=0, data=system_control)
    plcObj.db_write(db_number=50, start=0, data=control_data)
    plcObj.write_area(area=snap7.type.Areas.PE, db_number=0, start=0, data=di)
    plcObj.write_area(area=snap7.type.Areas.PA, db_number=0, start=0, data=do)

def parse_json(attack_name):
    attack_path = os.path.join(os.getcwd(), "attacks", attack_name)
    print(attack_path)
    with open(attack_path, 'r') as file:
        attack_data = json.load(file)
    attack_config = attack_data['attack_config']
    attack_time = attack_data['index']
    return attack_config, attack_time

def main():

    args = parse_param()
    idx = args.idx
    filename = f"raw{idx}.csv"
    attack_name = f"attack_{idx}.json"
    alarm_indexs = [32, 33, 34, 35, 36, 37, 38, 44, 45, 64, 65, 66, 104, 105, 106, 107, 108, 109, 110, 111, 116, 117, 118, 119, 120, 123, 124, 125]
    attack_config, attack_time = parse_json(attack_name)

    column_names = ['Timestamp', 'label'] + system_control_names + control_data_names + di_names + do_names
    data =[]


    plcObj = connect_to_plc(verbose=False)
    counter = 0
    label = 0

    attack_path = os.path.join(os.getcwd(), "attacks", attack_name)
    with open(attack_path, 'r+') as file:
        attack_data = json.load(file)


    # set_stacking_mode(plcObj=plcObj)

    while True:
        print(f"counter: {counter}")
        # print("Press 'q' to exit the loop.")
        counter += 1
        system_control = read_system_contorl(plcObj=plcObj)
        control_data = read_control_data(plcObj=plcObj)
        di = read_DI(plcObj=plcObj)
        do = read_DO(plcObj=plcObj)
        stat = read_robot_stat(plcObj=plcObj)
        
        if counter >= attack_time:
            print(f"apply attack at time {attack_time}")
            apply_attack(attack_config, plcObj)
            label = 1
        
        current_time = get_timestamp()
        current_data = [current_time, label] + system_control + control_data + di + do
        # print(len(current_data))
        data.append(current_data)
        
        tmp_data = system_control + control_data + di + do
        tmp_data_array = numpy.array(tmp_data)
        alarm = tmp_data_array[alarm_indexs]
        if numpy.sum(alarm) > 0:
            print(f"raise alarm, break")
            attack_data["reason"] = "raise alarm"
            break
        if (stat[0] == True) and (stat[1] == True) and (stat[2] == True):
            print(f"reseive finish signal, break")
            attack_data["reason"] = "reseive finish signal"
            break
        if counter > 530:
            print(f"timeout, break")
            attack_data["reason"] = "timeout, unfinish"
            break
        if keyboard.is_pressed('q'):
            break
        time.sleep(0.5)

    with open(attack_path, 'w') as file:
        json.dump(attack_data, file, indent=4)
    
    plcObj.disconnect()
    
    print(f"total collect {counter} data points, then save to file {filename}")
    data_path = os.path.join(os.getcwd(), "raw_data", filename)
    df = pandas.DataFrame(data, columns=column_names)
    df.to_csv(data_path, index=False)


if __name__ == "__main__":
    main()