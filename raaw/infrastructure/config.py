"""
use the script below to initiate plc
python config.py -reset -mode stack 

"""

import snap7
import time
import argparse
from utils.utils import connect_to_plc, set_dbx_bit, get_dbx_bit, set_bit_in_byte, get_bit_from_byte
from channels import SIGNALS
def resetPLC(client):
    """
    Reset the PLC by setting specific bits.
    """
    try:
        print(f"try reset plc")
        # Set all mode to false
        for index in range(0,7):
            set_dbx_bit(client, 50, 224, index, 0)

        # Active Reset Operate
        set_dbx_bit(client, 501, 1, 0, 1)
        time.sleep(1)
        set_dbx_bit(client, 501, 1, 0, 0)


        mutant_sensor_settings = [
            sensor for sensor in SIGNALS if sensor['name'].startswith('Mutant_')
        ]

        # Reset all mutant sensors to 0
        for signal in mutant_sensor_settings:
            area = snap7.type.Areas[signal["area"]]
            data = client.read_area(area, signal["dbnumber"], signal["start"], signal["amount"])
            byte = data[0]
            byte = set_bit_in_byte(byte, signal["bit_index"], 0)
            client.write_area(area, signal["dbnumber"], signal["start"], bytearray([byte]))
     

    except Exception as e:
        print(f"Failed to execute PLC operations: {e}\n")

def mode_stack(client):
    """
    Select the stack mode by setting specific bits.
    """
    try:
        set_dbx_bit(client, 50, 224, 0, 1)
        print("Set DB50.DBX224.0 to 1")
    except Exception as e:
        print(f"Failed to execute PLC operations: {e}")


def set_mutant_sensor(client, mutant_type, value):
    """
    Set the specified mutant sensor and its value.

    Parameters:
    client (snap7.client.Client): The Snap7 client object for PLC connection.
    mutant_type (str): The type of mutant sensor, e.g., "well", "conveyor".
    value (int): The value to set for the mutant sensor.
    """
    sensor_name = f"Mutant_{mutant_type.capitalize()}"
    sensor_value_name = f"{sensor_name}_Value"

    try:
        # Find the sensor and its value control in the SIGNALS list
        sensor = next((s for s in SIGNALS if s['name'] == sensor_name), None)
        sensor_value = next((s for s in SIGNALS if s['name'] == sensor_value_name), None)

        if not sensor or not sensor_value:
            print(f"Sensor or sensor value not found: {sensor_name}, {sensor_value_name}")
            return

        # Prepare to write to the sensor
        sensor_area = snap7.type.Areas[sensor['area']]
        sensor_data = client.read_area(sensor_area, sensor['dbnumber'], sensor['start'], sensor['amount'])
        new_sensor_byte = set_bit_in_byte(sensor_data[0], sensor['bit_index'], 1)  # Activating sensor
        client.write_area(sensor_area, sensor['dbnumber'], sensor['start'], bytearray([new_sensor_byte]))

        # Prepare to write the sensor value
        value_area = snap7.type.Areas[sensor_value['area']]
        value_data = client.read_area(value_area, sensor_value['dbnumber'], sensor_value['start'], sensor_value['amount'])
        new_value_byte = set_bit_in_byte(value_data[0], sensor_value['bit_index'], value)
        client.write_area(value_area, sensor_value['dbnumber'], sensor_value['start'], bytearray([new_value_byte]))

        print(f"{sensor_name} set to 1 and {sensor_value_name} set to {value}")

    except Exception as e:
        print(f"Error setting mutant sensor: {str(e)}")



# Extracting mutant types
mutant_types = set()
for signal in SIGNALS:
    if "Mutant_" in signal['name'] and not "Value" in signal['name']:
        mutant_type = signal['name'].replace("Mutant_", "")
        mutant_types.add(mutant_type.lower())  # Normalize to lower case for uniformity

mutant_type_choices = list(mutant_types)  # Convert set to list to use in argparse choices

parser = argparse.ArgumentParser(description='PLC Operation Script')
parser.add_argument('-reset', action='store_true', help='Reset the PLC')
parser.add_argument('-mode', choices=['stack'], required=False, help='Specify the mode of operation')
parser.add_argument('-mutant', choices=mutant_type_choices, help='Specify the mutant sensor category to modify')
parser.add_argument('-mutant_value', type=int, choices=[0, 1], help='Set the value for the selected mutant sensor')

args = parser.parse_args()

client = connect_to_plc()
print("Connected to PLC")

if args.reset == True:
    resetPLC(client)

if args.mode == 'stack':
    mode_stack(client)

if args.mutant and args.mutant_value is not None:
    set_mutant_sensor(client, args.mutant, args.mutant_value)

client.disconnect()
print("Disconnected from PLC")
