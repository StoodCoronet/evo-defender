import torch, os

def get_env_variable(var_name, default_value, var_type=str):
    value = os.getenv(var_name)
    if value is None:
        return default_value
    return var_type(value)

DEVICE = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

ADS_LENGTH = get_env_variable("ADS_LENGTH", 40, int)

num_i = ADS_LENGTH * 178
num_h = 256
num_o = 256
dropout = 0.3
ADS_PARAM = (num_i, num_h, num_o, dropout)