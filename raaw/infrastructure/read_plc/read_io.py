"""
this file is use to read DI and DO
"""
import os, sys
sys.path.append('..')
from utils.read_by_type import read_db_bool, read_db_byte, read_db_int
from utils.utils import connect_to_plc, get_dbx_bit
from snap7.util import get_bool, get_real, get_int, get_byte, get_dword, get_word, set_bool
import snap7
import time

def read_DI(plcObj:snap7.client.Client):
    all_data = plcObj.read_area(area=snap7.type.Areas.PE, 
                                db_number=0, 
                                start=0, 
                                size=5)
    start = get_bool(all_data, 0, 0)
    end = get_bool(all_data, 0, 1)
    emergency_stop = get_bool(all_data, 0, 2)
    v20_feedback = get_bool(all_data, 0, 3)
    v20_fault = get_bool(all_data, 0, 4)
    
    fixture_1_detect = get_bool(all_data, 1, 6)
    fixture_2_detect = get_bool(all_data, 1, 7)

    warehouse_1_detect = get_bool(all_data, 2, 0)
    warehouse_2_detect = get_bool(all_data, 2, 1)
    warehouse_3_detect = get_bool(all_data, 2, 2)
    warehouse_4_detect = get_bool(all_data, 2, 3)
    warehouse_5_detect = get_bool(all_data, 2, 4)
    warehouse_6_detect = get_bool(all_data, 2, 5)
    belt_material_check = get_bool(all_data, 2, 6)
    access_switch_1 = get_bool(all_data, 2, 7)

    robot_signal_4 = get_bool(all_data, 3, 0)
    robot_signal_5 = get_bool(all_data, 3, 1)
    robot_signal_1 = get_bool(all_data, 3, 2)
    robot_signal_2 = get_bool(all_data, 3, 3)
    robot_signal_3 = get_bool(all_data, 3, 4)
    pre_push_limit = get_bool(all_data, 3, 6)
    post_push_limit = get_bool(all_data, 3, 7)

    silo_check = get_bool(all_data, 4, 0)
    capacitance_check = get_bool(all_data, 4, 1)
    inductance_check = get_bool(all_data, 4, 2)
    color_check = get_bool(all_data, 4, 3)
    beam_check = get_bool(all_data, 4, 4)
    belt_material_check_1 = get_bool(all_data, 4, 6)
    access_switch_2 = get_bool(all_data, 4, 7)

    data = [
        start,
        end,
        emergency_stop,
        v20_feedback,
        v20_fault,
        fixture_1_detect,
        fixture_2_detect,
        warehouse_1_detect,
        warehouse_2_detect,
        warehouse_3_detect,
        warehouse_4_detect,
        warehouse_5_detect,
        warehouse_6_detect,
        belt_material_check,
        access_switch_1,
        robot_signal_4,
        robot_signal_5,
        robot_signal_1,
        robot_signal_2,
        robot_signal_3,
        pre_push_limit,
        post_push_limit,
        silo_check,
        capacitance_check,
        inductance_check,
        color_check,
        beam_check,
        belt_material_check_1,
        access_switch_2
    ]

    return data

def read_DO(plcObj:snap7.client.Client):
    all_data = plcObj.read_area(area=snap7.type.Areas.PA, 
                                db_number=0, 
                                start=0, 
                                size=5)
    v20_start_contorl = get_bool(all_data, 0, 0)
    v20_fix_speed_1 = get_bool(all_data, 0, 1)
    v20_fix_speed_2 = get_bool(all_data, 0, 2)
    v20_fault_confirm = get_bool(all_data, 0, 3)

    stop_indicator = get_bool(all_data, 1, 1)

    single_station = get_bool(all_data, 3, 3)
    sec_circuit = get_bool(all_data, 3, 2)
    safety_confirm = get_bool(all_data, 3, 0)

    material_push_cylender_control = get_bool(all_data, 1, 3)
    fault_indicator = get_bool(all_data, 1, 2)

    robot_low_high_operation = get_bool(all_data, 3, 5)
    robot_startup = get_bool(all_data, 3, 1)
    robot_reset = get_bool(all_data, 3, 4)

    robot_signal_10 = get_bool(all_data, 4, 1)
    robot_signal_11 = get_bool(all_data, 4, 2)
    robot_signal_12 = get_bool(all_data, 4, 3)
    robot_signal_13 = get_bool(all_data, 4, 4)
    robot_signal_7 = get_bool(all_data, 3, 6)
    robot_signal_8 = get_bool(all_data, 3, 7)
    robot_signal_9 = get_bool(all_data, 4, 0)

    operation_indicator = get_bool(all_data, 1, 0)
    conveyor_belt_control = get_bool(all_data, 1, 4)

    data = [
        v20_start_contorl,
        v20_fix_speed_1,
        v20_fix_speed_2,
        v20_fault_confirm,
        stop_indicator,
        single_station,
        sec_circuit,
        safety_confirm,
        material_push_cylender_control,
        fault_indicator,
        robot_low_high_operation,
        robot_startup,
        robot_reset,
        robot_signal_10,
        robot_signal_11,
        robot_signal_12,
        robot_signal_13,
        robot_signal_7,
        robot_signal_8,
        robot_signal_9,
        operation_indicator,
        conveyor_belt_control
    ]

    return data

def read_AI(plcObj:snap7.client.Client):
    all_data = plcObj.read_area(area=snap7.type.Areas.PE, 
                                db_number=0, 
                                start=0, 
                                size=110)
    v20_feedback_speed = get_word(all_data, 64)
    
    ControlDataLogStart = get_bool(all_data, 100, 0)
    ControlDataLogStop = get_bool(all_data, 100, 1)

    DataLogTag = get_int(all_data, 102)
    TransferDataStart = get_bool(all_data, 102, 0)
    
    Step_Number = get_int(all_data, 104)

    Mutant_Well = get_bool(all_data, 106, 0)
    Mutant_Conveyor = get_bool(all_data, 106, 1)
    Mutant_Capacitor = get_bool(all_data, 106, 2)
    Mutant_Tool1 = get_bool(all_data, 106, 3)
    Mutant_Detection = get_bool(all_data, 106, 4)
    Mutant_Pusher = get_bool(all_data, 106, 5)

    Signal_Well = get_bool(all_data, 107, 0)
    Signal_Conveyor = get_bool(all_data, 107, 1)
    Signal_Capacitor = get_bool(all_data, 107, 2)
    Signal_Tool1 = get_bool(all_data, 107, 3)
    Signal_Detection = get_bool(all_data, 107, 4)
    Signal_Pusher = get_bool(all_data, 107, 5)

    Mutant_Well_Value = get_bool(all_data, 108, 0)
    Mutant_Conveyor_Value = get_bool(all_data, 108, 1)
    Mutant_Capacitor_Value = get_bool(all_data, 108, 2)
    Mutant_Tool1_Value = get_bool(all_data, 108, 3)
    Mutant_Detection_Value = get_bool(all_data, 108, 4)
    Mutant_Pusher_Value = get_bool(all_data, 108, 5)

    Attack_Type = get_int(all_data, 103)

    Origin_Signal_Conveyor = get_bool(all_data, 100, 2)
    Origin_Signal_Pusher = get_bool(all_data, 100, 3)

    data = [
        v20_feedback_speed,
        ControlDataLogStart,
        ControlDataLogStop,
        DataLogTag,
        TransferDataStart,
        Step_Number,
        Mutant_Well,
        Mutant_Conveyor,
        Mutant_Capacitor,
        Mutant_Tool1,
        Mutant_Detection,
        Mutant_Pusher,
        Signal_Well,
        Signal_Conveyor,
        Signal_Capacitor,
        Signal_Tool1,
        Signal_Detection,
        Signal_Pusher,
        Mutant_Well_Value,
        Mutant_Conveyor_Value,
        Mutant_Capacitor_Value,
        Mutant_Tool1_Value,
        Mutant_Detection_Value,
        Mutant_Pusher_Value,
        Attack_Type,
        Origin_Signal_Conveyor,
        Origin_Signal_Pusher
    ]

    return data

def read_robot_stat(plcObj:snap7.client.Client):
    all_data = plcObj.read_area(area=snap7.type.Areas.PE, 
                                db_number=0, 
                                start=0, 
                                size=5)

    robot_signal_1 = get_bool(all_data, 3, 2)
    robot_signal_2 = get_bool(all_data, 3, 3)
    robot_signal_3 = get_bool(all_data, 3, 4)

    data = [
        robot_signal_1,
        robot_signal_2,
        robot_signal_3
    ]
    # print(f"io4: {robot_signal_4}")
    # print(f"io5: {robot_signal_5}")
    # print(f"io1: {robot_signal_1}")
    # print(f"io2: {robot_signal_2}")
    # print(f"io3: {robot_signal_3}")
    return data

def modify_IO(plcObj:snap7.client.Client):
    all_data = plcObj.read_area(area=snap7.type.Areas.PA, 
                                db_number=0, 
                                start=0, 
                                size=5)
    v20_start_contorl = get_bool(all_data, 0, 0)
    v20_fix_speed_1 = get_bool(all_data, 0, 1)
    v20_fix_speed_2 = get_bool(all_data, 0, 2)
    v20_fault_confirm = get_bool(all_data, 0, 3)
    print(v20_start_contorl)
    print(v20_fix_speed_1)
    print(v20_fix_speed_2)
    print(v20_fault_confirm)
    set_bool(bytearray_=all_data, byte_index=0, bool_index=0, value=True)
    plcObj.write_area(area=snap7.type.Areas.PA, db_number=0, start=0, data=all_data)
    all_data = plcObj.read_area(area=snap7.type.Areas.PA, 
                                db_number=0, 
                                start=0, 
                                size=5)
    v20_start_contorl = get_bool(all_data, 0, 0)
    v20_fix_speed_1 = get_bool(all_data, 0, 1)
    v20_fix_speed_2 = get_bool(all_data, 0, 2)
    v20_fault_confirm = get_bool(all_data, 0, 3)
    print(v20_start_contorl)
    print(v20_fix_speed_1)
    print(v20_fix_speed_2)
    print(v20_fault_confirm)

if __name__ == "__main__":
    
    plcObj = connect_to_plc(verbose=False)
    # while True:
    #     data = read_robot_stat(plcObj=plcObj)
    #     print(data)
    #     if (data[0] == True) and (data[1] == True) and (data[2] == True):
    #         print(f"reseive finish signal, break")
            
    #         result = plcObj.plc_stop()
    #         print(result)

    #         break
    #     time.sleep(1)
    modify_IO(plcObj=plcObj)
    
    plcObj.disconnect()