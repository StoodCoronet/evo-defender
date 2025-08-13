import os, torch
from config import DEVICE, ADS_LENGTH, ADS_PARAM
from utils import *
from model import mlp

def main(test_raw_path):
    test_data_list = process_to_traces_with_label(test_raw_path)
    
    test_data_trace_list = []
    for data in test_data_list:
        one_raw_data_trace, label_list = data
        idxs = [i for i in range(ADS_LENGTH, len(label_list))]
        label_tensor = torch.tensor(label_list)
        data_point = (one_raw_data_trace, label_tensor, idxs)
        test_data_trace_list.append(data_point)

    all_data = None
    for data in test_data_trace_list:
        if all_data == None:
            all_data = data
        else:
            all_data = merge_2_traces(all_data, data)
    all_data_loader = data_to_loader_idx(all_data, batch_size=1024 * 8 * 4, shuffle=False, drop_last=False)
    all_trace_length = all_data[0].shape[0]
    
    num_i, num_h, num_o, dropout = ADS_PARAM
    model = mlp(num_i, num_h, num_o, dropout).to(DEVICE)
    model_path = os.path.join('../', 'model', 'te', 'model68')
    model.load_state_dict(torch.load(model_path))
    model.eval()
    print(f"===================== Evaluation on Model =====================")
    pred_label, ground_truth = test_for_label(model, all_data_loader, torch.nn.MSELoss(), label_length=all_trace_length)
    pred_label_list, ground_truth_list = split_labels(pred_label, ground_truth, test_data_trace_list)
    threshold = ADS_THRESHOLD
    eval_by_threshold(pred_label_list, ground_truth_list, threshold)
    eval_by_attack(pred_label_list, ground_truth_list, threshold)
    print(f"===================== Evaluation Model fin =====================")
    
if __name__ == "__main__":
    test_raw_path = os.path.join('../', 'data', 'te', 'raw')
    main(test_raw_path=test_raw_path)