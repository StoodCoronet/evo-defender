
from pathlib import Path
import torch, os

def get_env_variable(var_name, default_value, var_type=str):
    value = os.getenv(var_name)
    if value is None:
        return default_value
    return var_type(value)

ROOT_DIR = str(Path(__file__).parent.resolve())
DEVICE = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

ADS_LENGTH = get_env_variable("ADS_LENGTH", 50, int)
num_i = ADS_LENGTH * 50
num_h = 512
num_o = 128
dropout = 0.3
ADS_PARAM = (num_i, num_h, num_o, dropout)
TARGET_NUM = 1

TE_CONFIG = [
    -8,     7.5/60,     -4,     15/60, 
    0.8,    60/60,      0.01,   0.001/60,
    1.6e-6, 0.001/60,   1.8e-6, 0.001/60,
    0.003,  0.001/60,   0.01,   0.001/60,
    4e-4,   0.001/60,   4e-4,   0.001/60,
    3.2,    120/60,     -1e-3,  200/60,
    -2e-4,  200/60,     -1e-4,  20/60,
    -0.4,   100/60,     2e-4,   1, 
    0.1,    3e-4,       2,      0.1
]
ADS_THRESHOLD = 100
MAX_TRACE_LENGTH = 24000