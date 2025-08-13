import os, sys, re, torch, json, scipy.io
from config import ROOT_DIR, DEVICE, ADS_LENGTH, ADS_PARAM, MAX_TRACE_LENGTH, ADS_THRESHOLD, TE_CONFIG
from torch.utils.data import Dataset, DataLoader
from typing import Any

def sort_files_by_number(file_list: list[str]) -> list[str]:  
    def extract_number(file_name: str) -> int:  
        match = re.search(r'_(\d+)$', file_name)  
        return int(match.group(1)) if match else -1  

    return sorted(file_list, key=extract_number)  

def craft_config_from_attack(config, length):
    te_config = torch.tensor(TE_CONFIG)
    attack_config = torch.tensor(config)
    
    attacked_config_tensor = te_config + te_config * attack_config
    
    if length < 10000:
        te_config_tensor = te_config.unsqueeze(0).repeat(length, 1)
    elif 10000 <= length <= 14000:
        te_config_tensor = te_config.unsqueeze(0).repeat(10000, 1)
        attacked_config_tensor = attack_config.unsqueeze(0).repeat(length-10000, 1)
        te_config_tensor = torch.cat((te_config_tensor, attacked_config_tensor), dim=0)
    else:
        te_config_tensor_1 = te_config.unsqueeze(0).repeat(10000, 1)
        attacked_config_tensor = attack_config.unsqueeze(0).repeat(4000, 1)
        te_config_tensor = torch.cat((te_config_tensor_1, attacked_config_tensor), dim=0)
        te_config_tensor_2 = te_config.unsqueeze(0).repeat(length-14000, 1)
        te_config_tensor = torch.cat((te_config_tensor, te_config_tensor_2), dim=0)
        
    return te_config_tensor

def read_raw_trace_under_folder(folder_path):
    sensor_file_path = os.path.join(folder_path, "sensors.mat")
    actuators_file_path = os.path.join(folder_path, "actuators.mat")
    simout_file_path = os.path.join(folder_path, "simout.mat")
    attack_json_file_path = os.path.join(folder_path, "attack.json")

    sensor_file = scipy.io.loadmat(sensor_file_path)
    actuators_file = scipy.io.loadmat(actuators_file_path)
    simout_file = scipy.io.loadmat(simout_file_path)
    sensor_tensor = torch.tensor(sensor_file['sensors'])
    actuators_tensor = torch.tensor(actuators_file['actuators'])
    simout_tensor = torch.tensor(simout_file['simout'])

    with open(attack_json_file_path, 'r') as json_file:
        data = json.load(json_file)
    config = data.get("config").get("config")
    config_tensor = craft_config_from_attack(config=config, length=sensor_tensor.shape[0])
    actuators1 = actuators_tensor[:, 0:4]
    actuators2 = actuators_tensor[:, 5:8]
    actuators3 = actuators_tensor[:, 9:11]
    actuator = torch.cat((actuators1, actuators2, actuators3), dim=1)
    
    one_raw_data_trace = torch.cat((simout_tensor, actuator, config_tensor), dim=1)
    
    return one_raw_data_trace
    

def analyze_data_trace(data_trace):
    label = torch.zeros(7)
    if data_trace.shape[0] < MAX_TRACE_LENGTH:
        label[0] = 1
        label[1] = 1
    return label

def sort_files_by_number(file_list: list[str]) -> list[str]:  
    # Define a function to extract the number from the file name  
    def extract_number(file_name: str) -> int:  
        match = re.search(r'_(\d+)$', file_name)  
        return int(match.group(1)) if match else -1  

    # Sort the file list using the extracted number  
    return sorted(file_list, key=extract_number)  

def process_to_traces_with_label(test_raw_path):
    test_traces_with_label = []
    
    file_names = os.listdir(test_raw_path)
    file_names = sort_files_by_number(file_names)
    for folders in file_names:
        folder = os.path.join(test_raw_path, folders)
        one_raw_data_trace = read_raw_trace_under_folder(folder)
        trace_length = one_raw_data_trace.shape[0]
        if trace_length >= 10000 and trace_length <= 24000-10:
            label = analyze_data_trace(one_raw_data_trace)
            normal_label = [0] * 10000
            analyze_label = [label[0]] * (trace_length - 10000)
            label_list = normal_label + analyze_label
            test_traces_with_label.append((one_raw_data_trace, label_list))
    return test_traces_with_label

def merge_2_traces(data_traces1, data_traces2):
    traces1, labels1, idxs1 = data_traces1
    traces2, labels2, idxs2 = data_traces2
    traces = torch.cat((traces1, traces2), dim=0)
    labels = torch.cat((labels1, labels2), dim=0)
    idxs = idxs1 + [i + traces1.shape[0] for i in idxs2]
    return (traces, labels, idxs)

class TEClassifyDatasetIdx(Dataset):
    def __init__(self, traces, labels, idx, trace_length) -> None:
        self.traces = traces
        self.labels = labels
        self.idx = idx
        self.trace_length = trace_length
        
    def __len__(self):
        return len(self.idx)
    
    def __getitem__(self, index) -> Any:
        trace = self.traces[self.idx[index]-self.trace_length:self.idx[index]]
        label = self.labels[self.idx[index]-1]
        return (trace, label, self.idx[index])

def data_to_loader_idx(data, batch_size, shuffle, drop_last):
    merged_trace, merged_label, merged_idx = data
    loader = TEClassifyDatasetIdx(traces=merged_trace, labels=merged_label, idx=merged_idx, trace_length=ADS_LENGTH)
    loader = DataLoader(dataset=loader, batch_size=batch_size, shuffle=shuffle, drop_last=drop_last)
    return loader

def test_for_label(model, test_loader, loss_fn, label_length):
    model.eval()
    eval_loss = 0.0
    mean = torch.load(os.path.join("../", "data", "te", "mean.pt")).to(DEVICE)
    std = torch.load(os.path.join("../", "data", "te", "std.pt")).to(DEVICE)
    pred_label = [0] * label_length
    ground_truth = [0] * label_length
    with torch.no_grad():
        for i, data in enumerate(test_loader):
            print(f"{i}/{len(test_loader)}", end="\r")
            trace, label, idx = data
            norm_x = trace.to(DEVICE)
            norm_x = ((norm_x - mean) / std)[:,:,:-36].float()
            y = label.to(DEVICE).unsqueeze(1)
            output = model(norm_x)
            y_hat = output[-1]
            loss = loss_fn(y_hat, y)
            eval_loss += loss.item()
            pred = (y_hat >= 0.5).float()
            for i in range(len(idx)):
                pred_label[idx[i]] = pred[i].item()
                ground_truth[idx[i]] = y[i].item()
    return pred_label, ground_truth

def split_labels(pred_label, ground_truth, test_data_point_list):
    pred_label_list = []
    ground_truth_list = []
    count = 0
    for data in test_data_point_list:
        trace, label, idx = data
        pred_label_list.append(pred_label[count:count+trace.shape[0]])
        ground_truth_list.append(ground_truth[count:count+trace.shape[0]])
        count += trace.shape[0]
    return pred_label_list, ground_truth_list

def eval_by_threshold(pred_label_list, ground_truth_list, threshold):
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
        false_alarm = 0
        correct_judge = 0
        mis_detect = 0
        true_positive = 0
        count = 0
        ground = len(pred_label) < MAX_TRACE_LENGTH
        for index, y_hat, y in zip(range(len(pred_label)), pred_label, ground_truth):
            if y_hat == 1:
                count += 1
            else:
                count = 0
            if count >= threshold:
                if index < 10000:
                    false_alarm = 1
                else:
                    if ground == True:
                        correct_judge = 1
                        true_positive = 1
                        return false_alarm, mis_detect, (correct_judge, index), true_positive
                    else:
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
    detect_indexs = []
    for pred_label, ground_truth in zip(pred_label_list, ground_truth_list):
        false_alarm, mis_detect, (correct_judge, index), true_positive = eval_one_trace(pred_label, ground_truth)
        false_alarms += false_alarm
        mis_detects += mis_detect
        correct_judges += correct_judge
        true_positives += true_positive
        if index != None:
            detect_indexs.append(index-10000)
        trace_result_list.append((false_alarm, mis_detect, correct_judge))
    print(f"False Alarms: {false_alarms}/{len(pred_label_list)}, Mis Detects: {mis_detects}/{len(pred_label_list)}, Correct Alarms: {correct_judges}/{len(pred_label_list)}")
    return false_alarms, mis_detects, correct_judges, trace_result_list