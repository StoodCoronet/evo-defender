@echo off

python read_write_init_mem.py

echo running first
python .\config.py -reset -mode stack 


echo running second

python .\plc_recorder.py --filename raw4.csv