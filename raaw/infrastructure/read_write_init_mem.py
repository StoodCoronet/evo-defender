import snap7
import numpy
import os
from read_plc.read_db import read_system_contorl, read_control_data
from read_plc.read_io import read_DI, read_DO, read_robot_stat
from utils.utils import connect_to_plc


def read_mem():
    plcObj = connect_to_plc(verbose=False)

    system_contorl = plcObj.db_read(db_number=501, start=0, size=1148)
    control_data = plcObj.db_read(db_number=50, start=0, size=248)
    di = plcObj.read_area(area=snap7.type.Areas.PE, 
                                db_number=0, 
                                start=0, 
                                size=5)
    do = plcObj.read_area(area=snap7.type.Areas.PA, 
                                db_number=0, 
                                start=0, 
                                size=5)
    
    base_path = os.getcwd()
    base_path = os.path.join(base_path, 'init_data')
    numpy.save(os.path.join(base_path, 'system_control'), system_contorl)
    numpy.save(os.path.join(base_path, 'control_data'), control_data)
    numpy.save(os.path.join(base_path, 'di'), di)
    numpy.save(os.path.join(base_path, 'do'), do)

def write_men():
    base_path = os.getcwd()
    base_path = os.path.join(base_path, 'init_data')
    system_contorl = numpy.load(os.path.join(base_path, 'system_control.npy'))
    control_data = numpy.load(os.path.join(base_path, 'control_data.npy'))
    di = numpy.load(os.path.join(base_path, 'di.npy'))
    do = numpy.load(os.path.join(base_path, 'do.npy'))

    plcObj = connect_to_plc(verbose=False)
    plcObj.db_write(db_number=501, start=0, data=system_contorl)
    plcObj.db_write(db_number=50, start=0, data=control_data)
    plcObj.write_area(area=snap7.type.Areas.PE, db_number=0, start=0, data=di)
    plcObj.write_area(area=snap7.type.Areas.PA, db_number=0, start=0, data=do)



if __name__ == "__main__":
    # read_mem()
    write_men()