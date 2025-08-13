import os, torch
from config import DEVICE, ADS_LENGTH, ADS_PARAM
from utils import *
from model import mlp

def main(data_path, batch_size):

    data_trace_list, trace_info = load_test_traces_in_order(data_path)
    useful_data_trace_list = [data_trace_list[i] for i in range(len(data_trace_list)) if (trace_info[i][1] == "successful")]
    
    all_data = None
    for data in useful_data_trace_list:
        if all_data == None:
            all_data = data
        else:
            all_data = merge_2_traces(all_data, data)
            
    all_loader = get_loader_with_param(traces=all_data[0], labels=all_data[1], idx=all_data[2], trace_length=ADS_LENGTH, batch_size=batch_size)
    all_trace_length = all_data[0].shape[0]    
    
    num_i, num_h, num_o, dropout = ADS_PARAM
    model = mlp(num_i, num_h, num_o, dropout).to(DEVICE)
    model.load_state_dict(torch.load(os.path.join('../' 'model', 'raaw', 'model')))

    model.eval()
    model = model.to(DEVICE)
    print(f"===================== Evaluation on Model =====================")
    pred_label, ground_truth = test_for_label(model, all_loader, torch.nn.MSELoss(), label_length=all_trace_length)
    pred_label_list, ground_truth_list = split_labels(pred_label, ground_truth, useful_data_trace_list)
    threshold = 10
    eval_by_threshold(pred_label_list, ground_truth_list, threshold)
    eval_by_attack(pred_label_list, ground_truth_list, threshold)
    print(f"===================== Evaluation Model fin =====================")

    
if __name__ == "__main__":
    
    data_path = os.path.join("../", "data", "raaw", "raw")
    main(data_path=data_path, batch_size=2048)