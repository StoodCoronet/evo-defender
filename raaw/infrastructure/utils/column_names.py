system_control_names = [
    'Enable',                   # condition
    'Man_Auto', 
    'AutoLine',
    'NoPart',
    'Ack',
    'Start',                    # condition
    'Stop',                     # condition
    'Reset',                    # condition
    'Safety_Confirm',           # condition
    'Job_Mode',
    'Mode_Confirm',
    'Step_by_Step',
    'Next_Step',
    'Next_Step_Passby_Allow',
    'Next_Step_Passby',
    'Set_Step',                 # int
    'Set_Step_Confirm',
    'Loop_Mode',
    'Enable_Status',
    'Man_Status',
    'Auto_Status',
    'AutoLocal_Mode',
    'Nopart_Mode',
    'Mode_Status',              # int
    'Safety_Status',
    'Run_Status',
    'Running_Status',
    'Stop_Status',
    'End_Work_Status',
    'CycleHome_Status',
    'ValveHome_Status',
    'Step_Number',              # int
    'All_Alarm',                    # alarm
    'Alarm_ESTOP',                  # alarm
    'Alarm_LIG_SCR',                # alarm
    'Alarm_Lock',                   # alarm
    'Alarm_Valve',                  # alarm
    'Alarm_Drive',                  # alarm
    'Alarm_Servo',                  # alarm
    'safety_device_fault',          # word
    'solenoid_valve_fault',         # word
    'device_communication_fault',   # word
    'variable_freuqency_fault',     # word
    'servo_drive_fault',            # word
    'process_alarm',                # word # alarm
    'heart_beat_packet_alarm',      # word # alarm
    'Robot_GET_PLC_0',
    'Robot_GET_PLC_1',
    'Robot_GET_PLC_2',
    'Robot_GET_PLC_3',
    'Robot_GET_PLC_4',
    'Robot_GET_PLC_5',
    'Robot_GET_PLC_12',
    'ROB_Speed_Control',
    'ROB_Redy'
]


control_data_names = [
    'Valve_01_Man_Auto',
    'Valve_01_Man_Work',
    'Valve_01_Man_Home',
    'Valve_01_Ack',
    'Valve_01_Work_Pos',
    'Valve_01_Home_Pos',
    'Valve_01_Enable',
    'Valve_01_Status',              # int
    'Valve_01_Code',                # int
    'Valve_01_All_Alarm',           # alarm
    'Valve_01_Work_Alarm',          # alarm
    'Valve_01_Home_Alarm',          # alarm
    'Valve_01_Control_Auto_Work',
    'Valve_01_Control_Auto_Home',
    'Valve_01_Auto_Auto_Work',
    'Valve_01_Auto_Auto_Home',
    'BLDC_01_Enable',
    'BLDC_01_Man_Auto',
    'BLDC_01_Man_FWD_Start',
    'BLDC_01_Man_REV_Start',
    'BLDC_01_Man_Stop',
    'BLDC_01_Auto_FWD_Start',
    'BLDC_01_Auto_REV_Start',
    'BLDC_01_Auto_Stop',
    'BLDC_01_Fault',
    'BLDC_01_Speed_Man',            # int
    'BLDC_01_Speed_Auto',           # int
    'BLDC_01_Enable_Out',
    'BLDC_01_FWD_Out',
    'BLDC_01_REV_Out',
    'BLDC_01_Stop_Out',
    'BLDC_01_Runing',
    'BLDC_01_Fault_Out',
    'BLDC_01_Speed_Out',            # int
    'Mode_0',
    'Mode_1',
    'Mode_2',
    'Mode_3',
    'Mode_4',
    'Mode_5',
    'Mode_6',
    'Mode_Selection',               # int
    'Cycle_Status_track_1',
    'Cycle_Status_track_2',
    'Cycle_Status_track_3',
    'Cycle_Status_track_4',
    'Cycle_Status_track_5',
    'Cycle_Status_track_6',
    'Cycle_Status_tracking',
    'Cycle_Alarm_Mode_1_1',         # alarm
    'Cycle_Alarm_Mode_1_2',         # alarm
    'Cycle_Alarm_Mode_1_3',         # alarm
    'Cycle_Alarm_Mode_1_4',         # alarm
    'Cycle_Alarm_Mode_1_5',         # alarm
    'Cycle_Alarm_Mode_1_6',         # alarm
    'Cycle_Alarm_Mode_1_7',         # alarm
    'Cycle_Alarm_Mode_2_1',         # alarm
    'Cycle_All_Alarm',              # alarm
    'Color1',                       # int
    'Color2',                       # int
    'All_Gripper_States',
    'All_Gripper_Alarm',            # alarm
    'ROB_Ready_Alarm',              # alarm
    'CycleHome_Alarm',              # alarm
    'Axis_All_Alarm',               # alarm
    'Initialization_Alarm',         # alarm
    'Initialization_Finish',
    'Workppiece_Process_Finish',
    'Heart_Beat_Alarm_1',           # alarm
    'Heart_Beat_Alarm_2',           # alarm
    'Heart_Beat_Alarm_3',           # alarm
    'Frequency_SU'                  # real
]

# len = 29
di_names = [
    'start',
    'end',
    'emergency_stop',
    'v20_feedback',
    'v20_fault',
    'fixture_1_detect',
    'fixture_2_detect',
    'warehouse_1_detect',
    'warehouse_2_detect',
    'warehouse_3_detect',
    'warehouse_4_detect',
    'warehouse_5_detect',
    'warehouse_6_detect',
    'belt_material_check',
    'access_switch_1',
    'robot_signal_4',
    'robot_signal_5',
    'robot_signal_1',
    'robot_signal_2',
    'robot_signal_3',
    'pre_push_limit',
    'post_push_limit',
    'silo_check',
    'capacitance_check',
    'inductance_check',
    'color_check',
    'beam_check',
    'belt_material_check_1',
    'access_switch_2'
]

# len = 22
do_names = [
    'v20_start_contorl',
    'v20_fix_speed_1',
    'v20_fix_speed_2',
    'v20_fault_confirm',
    'stop_indicator',
    'single_station',
    'sec_circuit',
    'safety_confirm',
    'material_push_cylender_control',
    'fault_indicator',
    'robot_low_high_operation',
    'robot_startup',
    'robot_reset',
    'robot_signal_10',
    'robot_signal_11',
    'robot_signal_12',
    'robot_signal_13',
    'robot_signal_7',
    'robot_signal_8',
    'robot_signal_9',
    'operation_indicator',
    'conveyor_belt_control'
]

column_names = system_control_names + control_data_names + di_names + do_names

def get_index(column_name):
    try:
        return column_names.index(column_name)
    except ValueError:
        return -1
    
def get_colunm_name(index):
    return column_names[index]

def print_non_bool_index():
    indices = []
    indices.append(get_index('Set_Step'))                        # int
    indices.append(get_index('Mode_Status'))                     # int
    indices.append(get_index('Step_Number'))                     # int
    indices.append(get_index('safety_device_fault'))             # word
    indices.append(get_index('solenoid_valve_fault'))            # word
    indices.append(get_index('device_communication_fault'))      # word
    indices.append(get_index('variable_freuqency_fault'))        # word
    indices.append(get_index('servo_drive_fault'))               # word
    indices.append(get_index('process_alarm'))                   # word
    indices.append(get_index('heart_beat_packet_alarm'))         # word
    indices.append(get_index('Valve_01_Status'))                 # int
    indices.append(get_index('Valve_01_Code'))                   # int
    indices.append(get_index('BLDC_01_Speed_Man'))               # int
    indices.append(get_index('BLDC_01_Speed_Auto'))              # int
    indices.append(get_index('BLDC_01_Speed_Out'))               # int
    indices.append(get_index('Mode_Selection'))                  # int
    indices.append(get_index('Color1'))                          # int
    indices.append(get_index('Color2'))                          # int
    indices.append(get_index('Frequency_SU'))                    # real
    print(indices)
    non_bool_indices = [15, 23, 31, 39, 40, 41, 42, 43, 44, 45, 62, 63, 80, 81, 88, 96, 113, 114, 126]
    
def print_alarm_index():
    indices = []
    indices.append(get_index('All_Alarm'))
    indices.append(get_index('Alarm_ESTOP'))
    indices.append(get_index('Alarm_LIG_SCR'))
    indices.append(get_index('Alarm_Lock'))
    indices.append(get_index('Alarm_Valve'))
    indices.append(get_index('Alarm_Drive'))
    indices.append(get_index('Alarm_Servo'))
    indices.append(get_index('process_alarm'))
    indices.append(get_index('heart_beat_packet_alarm'))
    indices.append(get_index('Valve_01_All_Alarm'))
    indices.append(get_index('Valve_01_Work_Alarm'))
    indices.append(get_index('Valve_01_Home_Alarm'))
    indices.append(get_index('Cycle_Alarm_Mode_1_1'))
    indices.append(get_index('Cycle_Alarm_Mode_1_2'))
    indices.append(get_index('Cycle_Alarm_Mode_1_3'))
    indices.append(get_index('Cycle_Alarm_Mode_1_4'))
    indices.append(get_index('Cycle_Alarm_Mode_1_5'))
    indices.append(get_index('Cycle_Alarm_Mode_1_6'))
    indices.append(get_index('Cycle_Alarm_Mode_1_7'))
    indices.append(get_index('Cycle_Alarm_Mode_2_1'))
    indices.append(get_index('All_Gripper_Alarm'))
    indices.append(get_index('ROB_Ready_Alarm'))
    indices.append(get_index('CycleHome_Alarm'))
    indices.append(get_index('Axis_All_Alarm'))
    indices.append(get_index('Initialization_Alarm'))
    indices.append(get_index('Heart_Beat_Alarm_1'))
    indices.append(get_index('Heart_Beat_Alarm_2'))
    indices.append(get_index('Heart_Beat_Alarm_3'))
    print(indices)
    alarm_indices = [32, 33, 34, 35, 36, 37, 38, 44, 45, 64, 65, 66, 104, 105, 106, 107, 108, 109, 110, 111, 116, 117, 118, 119, 120, 123, 124, 125]
    
def get_db_length():
    print(len(system_control_names))
    print(len(control_data_names))
    print(len(di_names))
    print(len(do_names))
    
    print(system_control_names[55])
    
def print_stat_index():
    indices = []
    indices.append(get_index('robot_signal_1'))
    indices.append(get_index('robot_signal_2'))
    indices.append(get_index('robot_signal_3'))
    print(indices)
    stat_indices = [144, 145, 146]
    
    
if __name__ == "__main__":
    # get_db_length()
    # print(len(column_names))
    # print_stat_index()
    # print(len(column_names)) # = 178
    
    print(get_colunm_name(8))       #0
    print(get_colunm_name(76))      #1
    print(get_colunm_name(137))     #0
    print(get_colunm_name(174))     #1
    '''
    
    Safety_Confirm
    BLDC_01_Auto_FWD_Start
    warehouse_4_detect
    robot_signal_8
    
    '''