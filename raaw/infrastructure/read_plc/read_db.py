"""
this file is use to read DB501, DB50
"""
import os, sys
sys.path.append('..')
from utils.read_by_type import read_db_bool, read_db_byte, read_db_int
from utils.utils import connect_to_plc, get_dbx_bit
from snap7.util import get_bool, get_real, get_int, get_byte, get_dword, get_word
import snap7

def read_dbx_byte(client, db_number, target_byte):
    data = []
    for i in range(0, 8):
        data.append(get_dbx_bit(client=client, db_number=db_number, start_byte=target_byte, bit_index=i))
    return data

def read_system_contorl(plcObj:snap7.client.Client):
    # 读取所有附有交叉引用信息的变量
    all_data = plcObj.db_read(db_number=501, start=0, size=1148)
    # print("aaa")
    
    # ========= System Control =========
    # ========= Operate =========
    Enable = get_bool(all_data, byte_index=0, bool_index=0)
    # Simulation = get_bool(all_data, byte_index=0, bool_index=1)
    Man_Auto = get_bool(all_data, byte_index=0, bool_index=2)
    AutoLine = get_bool(all_data, byte_index=0, bool_index=3)
    NoPart = get_bool(all_data, byte_index=0, bool_index=4)
    Ack = get_bool(all_data, byte_index=0, bool_index=5)
    Start = get_bool(all_data, byte_index=0, bool_index=6)
    Stop = get_bool(all_data, byte_index=0, bool_index=7)

    Reset = get_bool(all_data, byte_index=1, bool_index=0)
    Safety_Confirm = get_bool(all_data, byte_index=1, bool_index=1)

    Job_Mode = get_byte(all_data, byte_index=4)

    Mode_Confirm = get_bool(all_data, byte_index=3, bool_index=0)
    Step_by_Step = get_bool(all_data, byte_index=3, bool_index=1)
    Next_Step = get_bool(all_data, byte_index=3, bool_index=2)
    Next_Step_Passby_Allow = get_bool(all_data, byte_index=3, bool_index=3)
    Next_Step_Passby = get_bool(all_data, byte_index=3, bool_index=4)

    Set_Step = get_int(all_data, byte_index=4)

    Set_Step_Confirm = get_bool(all_data, byte_index=6, bool_index=0)
    # Passby_Equipment = get_bool(all_data, byte_index=6, bool_index=1)
    Loop_Mode = get_bool(all_data, byte_index=6, bool_index=2)
    # IN_Request = get_bool(all_data, byte_index=6, bool_index=3)
    # OUT_Request = get_bool(all_data, byte_index=6, bool_index=4)
    # OUT_Request_Passby = get_bool(all_data, byte_index=6, bool_index=5)
    # ========= Status =========
    Enable_Status = get_bool(all_data, byte_index=30, bool_index=0)
    # Simulation_Status = get_bool(all_data, byte_index=30, bool_index=1)
    Man_Status = get_bool(all_data, byte_index=30, bool_index=2)
    Auto_Status = get_bool(all_data, byte_index=30, bool_index=3)
    AutoLocal_Mode = get_bool(all_data, byte_index=30, bool_index=4)
    Nopart_Mode = get_bool(all_data, byte_index=30, bool_index=5)

    Mode_Status = get_int(all_data, byte_index=32)
    
    Safety_Status = get_bool(all_data, byte_index=34, bool_index=0)
    Run_Status = get_bool(all_data, byte_index=34, bool_index=1)
    Running_Status = get_bool(all_data, byte_index=34, bool_index=2)
    Stop_Status = get_bool(all_data, byte_index=34, bool_index=3)
    End_Work_Status = get_bool(all_data, byte_index=34, bool_index=4)
    CycleHome_Status = get_bool(all_data, byte_index=34, bool_index=5)
    ValveHome_Status = get_bool(all_data, byte_index=34, bool_index=6)
    # Robot_Ready_Status = get_bool(all_data, byte_index=34, bool_index=7)

    # Motor_Ready_Status = get_bool(all_data, byte_index=35, bool_index=0)
    # Servo_Ready_Status = get_bool(all_data, byte_index=35, bool_index=1)

    Step_Number = get_int(all_data, byte_index=36)

    # IN_Request_Finish = get_bool(all_data, byte_index=38, bool_index=0)
    # OUT_Request_Finish = get_bool(all_data, byte_index=38, bool_index=1)
    # ========= Alarm =========
    All_Alarm = get_bool(all_data, byte_index=60, bool_index=0)
    Alarm_ESTOP = get_bool(all_data, byte_index=60, bool_index=1)
    # Alarm_Rob = get_bool(all_data, byte_index=60, bool_index=2)
    Alarm_LIG_SCR = get_bool(all_data, byte_index=60, bool_index=3)
    Alarm_Lock = get_bool(all_data, byte_index=60, bool_index=4)
    Alarm_Valve = get_bool(all_data, byte_index=60, bool_index=5)
    # Alarm_RFID = get_bool(all_data, byte_index=60, bool_index=6)
    Alarm_Drive = get_bool(all_data, byte_index=60, bool_index=7)
    
    Alarm_Servo = get_bool(all_data, byte_index=61, bool_index=0)

    # ========= DeviceStates =========
    
    # ========= Alarm =========
    safety_device_fault = get_word(all_data, byte_index=300)
    solenoid_valve_fault = get_word(all_data, byte_index=320)
    device_communication_fault = get_word(all_data, byte_index=380)
    variable_freuqency_fault = get_word(all_data, byte_index=400)
    servo_drive_fault = get_word(all_data, byte_index=420)
    process_alarm = get_word(all_data, byte_index=480)
    heart_beat_packet_alarm = get_word(all_data, byte_index=500)

    # ========= ROB_Control =========
    Robot_GET_PLC_0 = get_bool(all_data, byte_index=620, bool_index=0)
    Robot_GET_PLC_1 = get_bool(all_data, byte_index=620, bool_index=1)
    Robot_GET_PLC_2 = get_bool(all_data, byte_index=620, bool_index=2)
    Robot_GET_PLC_3 = get_bool(all_data, byte_index=620, bool_index=3)
    Robot_GET_PLC_4 = get_bool(all_data, byte_index=620, bool_index=4)
    Robot_GET_PLC_5 = get_bool(all_data, byte_index=620, bool_index=5)

    Robot_GET_PLC_12 = get_bool(all_data, byte_index=621, bool_index=4)

    ROB_Speed_Control = get_bool(all_data, byte_index=622, bool_index=0)
    ROB_Redy = get_bool(all_data, byte_index=622, bool_index=1)

    data = [
        Enable,
        Man_Auto,
        AutoLine,
        NoPart,
        Ack,
        Start,
        Stop,
        Reset,
        Safety_Confirm,
        Job_Mode,
        Mode_Confirm,
        Step_by_Step,
        Next_Step,
        Next_Step_Passby_Allow,
        Next_Step_Passby,
        Set_Step,
        Set_Step_Confirm,
        Loop_Mode,
        Enable_Status,
        Man_Status,
        Auto_Status,
        AutoLocal_Mode,
        Nopart_Mode,
        Mode_Status,
        Safety_Status,
        Run_Status,
        Running_Status,
        Stop_Status,
        End_Work_Status,
        CycleHome_Status,
        ValveHome_Status,
        Step_Number,
        All_Alarm,
        Alarm_ESTOP,
        Alarm_LIG_SCR,
        Alarm_Lock,
        Alarm_Valve,
        Alarm_Drive,
        Alarm_Servo,
        safety_device_fault,
        solenoid_valve_fault,
        device_communication_fault,
        variable_freuqency_fault,
        servo_drive_fault,
        process_alarm,
        heart_beat_packet_alarm,
        Robot_GET_PLC_0,
        Robot_GET_PLC_1,
        Robot_GET_PLC_2,
        Robot_GET_PLC_3,
        Robot_GET_PLC_4,
        Robot_GET_PLC_5,
        Robot_GET_PLC_12,
        ROB_Speed_Control,
        ROB_Redy
    ]
    return data


def read_control_data(plcObj):
    # 读取所有附有交叉引用信息的变量
    all_data = plcObj.db_read(db_number=50, start=0, size=248)
    # Valve_01
    # Operate
    Valve_01_Man_Auto = get_bool(all_data, byte_index=0, bool_index=0)
    Valve_01_Man_Work = get_bool(all_data, byte_index=0, bool_index=1)
    Valve_01_Man_Home = get_bool(all_data, byte_index=0, bool_index=2)
    Valve_01_Ack = get_bool(all_data, byte_index=0, bool_index=3)
    # Status
    Valve_01_Work_Pos = get_bool(all_data, byte_index=2, bool_index=0)
    Valve_01_Home_Pos = get_bool(all_data, byte_index=2, bool_index=1)
    Valve_01_Enable = get_bool(all_data, byte_index=2, bool_index=2)
    Valve_01_Status = get_int(all_data, byte_index=4)
    Valve_01_Code = get_int(all_data, byte_index=6)
    # Alarm
    Valve_01_All_Alarm = get_bool(all_data, byte_index=8, bool_index=0)
    Valve_01_Work_Alarm = get_bool(all_data, byte_index=8, bool_index=1)
    Valve_01_Home_Alarm = get_bool(all_data, byte_index=8, bool_index=2)
    # Control
    Valve_01_Control_Auto_Work = get_bool(all_data, byte_index=10, bool_index=0)
    Valve_01_Control_Auto_Home = get_bool(all_data, byte_index=10, bool_index=1)
    # Auto
    Valve_01_Auto_Auto_Work = get_bool(all_data, byte_index=12, bool_index=0)
    Valve_01_Auto_Auto_Home = get_bool(all_data, byte_index=12, bool_index=1)
    # BLDC_01
    BLDC_01_Enable = get_bool(all_data, byte_index=14, bool_index=0)
    BLDC_01_Man_Auto = get_bool(all_data, byte_index=14, bool_index=1)
    BLDC_01_Man_FWD_Start = get_bool(all_data, byte_index=14, bool_index=2)
    BLDC_01_Man_REV_Start = get_bool(all_data, byte_index=14, bool_index=3)
    BLDC_01_Man_Stop = get_bool(all_data, byte_index=14, bool_index=4)
    BLDC_01_Auto_FWD_Start = get_bool(all_data, byte_index=14, bool_index=5)
    BLDC_01_Auto_REV_Start = get_bool(all_data, byte_index=14, bool_index=6)
    BLDC_01_Auto_Stop = get_bool(all_data, byte_index=14, bool_index=7)
    
    BLDC_01_Fault = get_bool(all_data, byte_index=15, bool_index=0)
    
    BLDC_01_Speed_Man = get_int(all_data, byte_index=16)
    
    BLDC_01_Speed_Auto = get_int(all_data, byte_index=18)

    BLDC_01_Enable_Out = get_bool(all_data, byte_index=20, bool_index=0)
    BLDC_01_FWD_Out = get_bool(all_data, byte_index=20, bool_index=1)
    BLDC_01_REV_Out = get_bool(all_data, byte_index=20, bool_index=2)
    BLDC_01_Stop_Out = get_bool(all_data, byte_index=20, bool_index=3)
    BLDC_01_Runing = get_bool(all_data, byte_index=20, bool_index=4)
    BLDC_01_Fault_Out = get_bool(all_data, byte_index=20, bool_index=5)

    BLDC_01_Speed_Out = get_int(all_data, byte_index=22)

    # Cycle_Control
    # 码垛模式等其他模式
    Mode_0 = get_bool(all_data, byte_index=224, bool_index=0)
    Mode_1 = get_bool(all_data, byte_index=224, bool_index=1)
    Mode_2 = get_bool(all_data, byte_index=224, bool_index=2)
    Mode_3 = get_bool(all_data, byte_index=224, bool_index=3)
    Mode_4 = get_bool(all_data, byte_index=224, bool_index=4)
    Mode_5 = get_bool(all_data, byte_index=224, bool_index=5)
    Mode_6 = get_bool(all_data, byte_index=224, bool_index=6)
    Mode_Selection = get_int(all_data, byte_index=226)

    Cycle_Status_track_1 = get_bool(all_data, byte_index=228, bool_index=0)
    Cycle_Status_track_2 = get_bool(all_data, byte_index=228, bool_index=1)
    Cycle_Status_track_3 = get_bool(all_data, byte_index=228, bool_index=2)
    Cycle_Status_track_4 = get_bool(all_data, byte_index=228, bool_index=3)
    Cycle_Status_track_5 = get_bool(all_data, byte_index=228, bool_index=4)
    Cycle_Status_track_6 = get_bool(all_data, byte_index=228, bool_index=5)
    Cycle_Status_tracking = get_bool(all_data, byte_index=228, bool_index=6)

    Cycle_Alarm_Mode_1_1 = get_bool(all_data, byte_index=230, bool_index=0)
    Cycle_Alarm_Mode_1_2 = get_bool(all_data, byte_index=230, bool_index=1)
    Cycle_Alarm_Mode_1_3 = get_bool(all_data, byte_index=230, bool_index=2)
    Cycle_Alarm_Mode_1_4 = get_bool(all_data, byte_index=230, bool_index=3)
    Cycle_Alarm_Mode_1_5 = get_bool(all_data, byte_index=230, bool_index=4)
    Cycle_Alarm_Mode_1_6 = get_bool(all_data, byte_index=230, bool_index=5)
    Cycle_Alarm_Mode_1_7 = get_bool(all_data, byte_index=230, bool_index=6)
    Cycle_Alarm_Mode_2_1 = get_bool(all_data, byte_index=232, bool_index=0)

    Cycle_All_Alarm = get_bool(all_data, byte_index=234, bool_index=0)

    Color1 = get_int(all_data, 236)
    Color2 = get_int(all_data, 238)

    All_Gripper_States = get_bool(all_data, byte_index=240, bool_index=0)
    All_Gripper_Alarm = get_bool(all_data, byte_index=240, bool_index=1)
    ROB_Ready_Alarm = get_bool(all_data, byte_index=240, bool_index=2)
    CycleHome_Alarm = get_bool(all_data, byte_index=240, bool_index=3)
    Axis_All_Alarm = get_bool(all_data, byte_index=240, bool_index=4)
    Initialization_Alarm = get_bool(all_data, byte_index=240, bool_index=5)
    Initialization_Finish = get_bool(all_data, byte_index=240, bool_index=6)
    Workppiece_Process_Finish = get_bool(all_data, byte_index=240, bool_index=7)

    Heart_Beat_Alarm_1 = get_bool(all_data, byte_index=242, bool_index=0)
    Heart_Beat_Alarm_2 = get_bool(all_data, byte_index=242, bool_index=1)
    Heart_Beat_Alarm_3 = get_bool(all_data, byte_index=242, bool_index=2)

    Frequency_SU = get_real(all_data, byte_index=244)

    data = [
        Valve_01_Man_Auto,
        Valve_01_Man_Work,
        Valve_01_Man_Home,
        Valve_01_Ack,
        Valve_01_Work_Pos,
        Valve_01_Home_Pos,
        Valve_01_Enable,
        Valve_01_Status,
        Valve_01_Code,
        Valve_01_All_Alarm,
        Valve_01_Work_Alarm,
        Valve_01_Home_Alarm,
        Valve_01_Control_Auto_Work,
        Valve_01_Control_Auto_Home,
        Valve_01_Auto_Auto_Work,
        Valve_01_Auto_Auto_Home,
        BLDC_01_Enable,
        BLDC_01_Man_Auto,
        BLDC_01_Man_FWD_Start,
        BLDC_01_Man_REV_Start,
        BLDC_01_Man_Stop,
        BLDC_01_Auto_FWD_Start,
        BLDC_01_Auto_REV_Start,
        BLDC_01_Auto_Stop,
        BLDC_01_Fault,
        BLDC_01_Speed_Man,
        BLDC_01_Speed_Auto,
        BLDC_01_Enable_Out,
        BLDC_01_FWD_Out,
        BLDC_01_REV_Out,
        BLDC_01_Stop_Out,
        BLDC_01_Runing,
        BLDC_01_Fault_Out,
        BLDC_01_Speed_Out,
        Mode_0,
        Mode_1,
        Mode_2,
        Mode_3,
        Mode_4,
        Mode_5,
        Mode_6,
        Mode_Selection,
        Cycle_Status_track_1,
        Cycle_Status_track_2,
        Cycle_Status_track_3,
        Cycle_Status_track_4,
        Cycle_Status_track_5,
        Cycle_Status_track_6,
        Cycle_Status_tracking,
        Cycle_Alarm_Mode_1_1,
        Cycle_Alarm_Mode_1_2,
        Cycle_Alarm_Mode_1_3,
        Cycle_Alarm_Mode_1_4,
        Cycle_Alarm_Mode_1_5,
        Cycle_Alarm_Mode_1_6,
        Cycle_Alarm_Mode_1_7,
        Cycle_Alarm_Mode_2_1,
        Cycle_All_Alarm,
        Color1,
        Color2,
        All_Gripper_States,
        All_Gripper_Alarm,
        ROB_Ready_Alarm,
        CycleHome_Alarm,
        Axis_All_Alarm,
        Initialization_Alarm,
        Initialization_Finish,
        Workppiece_Process_Finish,
        Heart_Beat_Alarm_1,
        Heart_Beat_Alarm_2,
        Heart_Beat_Alarm_3,
        Frequency_SU
    ]
    return data

if __name__ == "__main__":
    plcObj = connect_to_plc()
    read_system_contorl(plcObj)
    plcObj.disconnect()