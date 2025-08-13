import torch, os
from torch.utils.data import Dataset, DataLoader
from config import DEVICE, ADS_LENGTH
from typing import Any
import csv

def merge_2_traces(data_traces1: tuple[torch.Tensor, list, list], data_traces2: tuple[torch.Tensor, list, list]):
    traces1, labels1, idxs1 = data_traces1
    traces2, labels2, idxs2 = data_traces2
    traces = torch.cat((traces1, traces2), dim=0)
    labels = labels1 + labels2
    new_idxs2 = [i + traces1.shape[0] for i in idxs2]
    idxs = idxs1 + new_idxs2
    return (traces, labels, idxs)

class ClassifyDataset(Dataset):
    def __init__(self, traces:torch.Tensor, idx:list, labels:list, trace_length) -> None:
        self.traces = traces
        self.labels = torch.tensor(labels)
        self.idx = torch.tensor(idx)
        self.trace_length = trace_length
        
        valid_idx = []
        for index in idx:
            trace = self.traces[index-self.trace_length:index]
            if trace.shape[0] != 0:
                valid_idx.append(index)
        self.idx = torch.tensor(idx)
            
        
    def __len__(self):
        return len(self.idx)
    
    def __getitem__(self, index) -> Any:
        trace = self.traces[self.idx[index]-self.trace_length:self.idx[index]]
        label = self.labels[self.idx[index]-1]
        return (trace, label, self.idx[index])

def get_loader_with_param(traces, labels, idx, trace_length, batch_size):
    return DataLoader(dataset=ClassifyDataset(traces, idx, labels, trace_length), batch_size=batch_size, shuffle=True, drop_last=False)

def test_for_label(model, test_loader, loss_fn, label_length):
    model.eval()
    eval_loss = 0.0
    mean = torch.load(os.path.join("../", "data", "raaw", "mean.pt")).to(DEVICE)
    std = torch.load(os.path.join("../", "data", "raaw", "std.pt")).to(DEVICE)
    pred_label = [0] * label_length
    ground_truth = [0] * label_length
    with torch.no_grad():
        for i, (data_point, label, idx) in enumerate(test_loader):
            print(f"{i}/{len(test_loader)}", end="\r")
            data_point = data_point.to(DEVICE)
            label = label.to(DEVICE)
            norm_data_point = normalize(data_point, mean, std)
            # norm_data_point = norm_data_point[:,:,-22-29:]
            output = model(norm_data_point.clone())
            label_hat = output[-1].squeeze()
            loss = loss_fn(label, label_hat)
            eval_loss += loss.item()
            pred = (label_hat >= 0.5).float()
            for i in range(len(idx)):
                try:  
                    pred_label[idx[i]] = pred[i].item()  
                    ground_truth[idx[i]] = label[i].item()  
                except Exception as e:  
                    print(f"Skipping index {i} due to error: {e}")  
                    continue  
    return pred_label, ground_truth

def normalize(x, mean, std):
    non_bool_index = [15, 23, 31, 39, 40, 41, 42, 43, 44, 45, 62, 63, 80, 81, 88, 96, 113, 114, 126]
    non_bool_features = x[:, :, non_bool_index]
    non_bool_mean = mean[non_bool_index]
    non_bool_std = std[non_bool_index]
    
    zero_std_mask = non_bool_std == 0  
    non_bool_std[zero_std_mask] = 1.0
    
    norm_non_bool_features = (non_bool_features - non_bool_mean) / non_bool_std
    
    nan_mask = torch.isnan(norm_non_bool_features)  
    inf_mask = torch.isinf(norm_non_bool_features) 
    
    norm_non_bool_features[nan_mask] = 0  
    norm_non_bool_features[inf_mask] = 1  
    
    x[:, :, non_bool_index] = norm_non_bool_features  
    
    return x

def split_labels(pred_label, ground_truth, test_data_point_list):
    pred_label_list = []
    ground_truth_list = []
    count = 0
    for data in test_data_point_list:
        trace, _, _ = data
        pred_label_list.append(pred_label[count:count+trace.shape[0]])
        ground_truth_list.append(ground_truth[count:count+trace.shape[0]])
        count += trace.shape[0]
    return pred_label_list, ground_truth_list


def eval_by_threshold(pred_label_list, ground_truth_list, threshold=10):
    pred_list = []
    true_list = []
    for pred_label, ground_label in zip(pred_label_list, ground_truth_list):
        for i in range(ADS_LENGTH, len(pred_label)-threshold):
            pred_window = pred_label[i:i+threshold]
            ground = ground_label[i+threshold]
            if sum(pred_window) >= threshold:
                pred = 1
            else:
                pred = 0
            pred_list.append(pred)
            true_list.append(ground)
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    accuracy = accuracy_score(true_list, pred_list)
    precision = precision_score(true_list, pred_list, zero_division=0)
    recall = recall_score(true_list, pred_list, zero_division=0)
    f1 = f1_score(true_list, pred_list, zero_division=0)
    print(f"Eval with th: Accuracy: {accuracy:.4f}, Precision: {precision:.4f}, Recall: {recall:.4f}, F1: {f1:.4f}")

def eval_by_attack(pred_label_list, ground_truth_list, threshold):
    def eval_one_trace(pred_label, ground_truth):
        attack_time = len(ground_truth)
        for i, val in enumerate(ground_truth):
            if val == 1:
                attack_time = i
                break
        
        false_alarm = 0
        correct_judge = 0
        mis_detect = 0
        true_positive = 0
        ground = sum(ground_truth) > 0
        for index, y_hat, _ in zip(range(len(pred_label)), pred_label, ground_truth):
            if y_hat == 1:
                count += 1
            else:
                count = 0
            if count >= threshold:
                if index <= attack_time:
                    # before attack, raise alamr -> false positive
                    false_alarm = 1
                else:
                    if ground == True:
                        # under a useful attack
                        correct_judge = 1
                        true_positive = 1
                        return false_alarm, mis_detect, (correct_judge, index-attack_time), true_positive
                    else:
                        # attack is useless
                        false_alarm = 1
                        return false_alarm, mis_detect, (correct_judge, None), true_positive
        if ground == True:
            mis_detect = 1
            return false_alarm, mis_detect, (correct_judge, None), true_positive
        else:
            correct_judge = 1
            return false_alarm, mis_detect, (correct_judge, None), true_positive
    
    false_alarms = 0
    mis_detects = 0
    correct_judges = 0
    true_positives = 0
    trace_result_list = []
    for pred_label, ground_truth in zip(pred_label_list, ground_truth_list):
        false_alarm, mis_detect, (correct_judge, _), true_positive = eval_one_trace(pred_label, ground_truth)
        false_alarms += false_alarm
        mis_detects += mis_detect
        correct_judges += correct_judge
        true_positives += true_positive
        trace_result_list.append((false_alarm, mis_detect, correct_judge))
    print(f"False Alarms: {false_alarms}/{len(pred_label_list)}, Mis Detects: {mis_detects}/{len(pred_label_list)}, Correct Alarms: {correct_judges}/{len(pred_label_list)}")
    return false_alarms, mis_detects, correct_judges, trace_result_list

def load_test_traces_in_order(data_path):
    # load csvs under data_path
    trace_list = []
    csv_names = os.listdir(data_path)
    sorted_csv_names = sorted(csv_names, key=lambda name: int(name[3:-4]))
    trace_info = []
    for trace_no, csv_name in enumerate(sorted_csv_names):
        trace_path = os.path.join(data_path, csv_name)
        with open(trace_path, 'r') as file:
            csv_reader = csv.reader(file)
            header = next(csv_reader)
            tensor_row_list = []
            attack_time = float("inf")
            for i, row in enumerate(csv_reader):
                timestamp = row[0]
                label = int(row[1])
                if label == 1 and i < attack_time:
                    attack_time = i
                data = row[2:]
                tensor_row = torch.tensor([float(1 if x.lower() == 'true' else 0 if x.lower() == 'false' else x) for x in data])
                tensor_row_list.append(tensor_row)
                
            if abs(attack_time - len(tensor_row_list)) < 20:
                # The alarm is detected directly by systems origin alarm system, 
                # which is not the target trace that our DL defender is trying to detect
                trace_info.append((trace_no, "instant detection"))
                trace_list.append(("skip", "skip", "skip"))
                continue
                
            data_tensor = torch.stack(tensor_row_list)
            data_tensor = data_tensor.float()
            stat_indices = [144, 145, 146]
            stat = data_tensor[:, stat_indices]
            target = torch.tensor([1.0, 1.0, 1.0])  
            matches = (stat == target).all(dim=1)  
            if matches.any():  
                # End signal match, attack unsuccessful
                trace_info.append((trace_no, "useless attack"))
                labels = [0 for i in range(data_tensor.size(0))]
            else:
                # End signal does not match, attack successful
                trace_info.append((trace_no, "successful"))
                labels = [0 if i < attack_time else 1 for i in range(data_tensor.size(0))]
            
            indices = [i+ADS_LENGTH for i in range(data_tensor.size(0)-ADS_LENGTH)]
            one_trace = (data_tensor, labels, indices)
            trace_list.append(one_trace)
    return trace_list, trace_info
