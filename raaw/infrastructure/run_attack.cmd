@echo off

echo running first
python read_write_init_mem.py

python .\config.py -reset -mode stack 

echo running second

python .\plc_recorder_with_attack.py --idx 14