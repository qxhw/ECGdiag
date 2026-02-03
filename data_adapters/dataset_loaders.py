import os
import json
import pandas as pd

def load_mimic_ecg(datapath):
    """
    读取MIMIC-III/IV格式的ECG信号和标签。
    返回：
      records: dict [record_id] = numpy数组 (channels, samples)
      labels: dict [record_id] = 标签(如心律类别)
    """
    # TODO: 加载MIMIC数据（此处仅为伪代码及提示，需针对你本地格式调整）
    records, labels = {}, {}
    # 遍历datapath目录，假设每个record一个子文件夹，信号为.npy或.csv，标签为meta.json或.csv
    for root, dirs, files in os.walk(datapath):
        for file in files:
            if file.endswith('.npy'):
                rec_id = file[:-4]
                signal = np.load(os.path.join(root, file))
                records[rec_id] = signal
                # 假设meta文件同名
                meta_file = os.path.join(root, rec_id + ".json")
                if os.path.exists(meta_file):
                    with open(meta_file) as f:
                        meta = json.load(f)
                    labels[rec_id] = meta.get('label', 'Unknown')
    return records, labels

def load_ptbxl_ecg(datapath):
    """
    读取PTB-XL数据库信号和标签。
    """
    import wfdb  # PTBXL为wfdb信号+csv标签
    # PTBXL: datapath里有records500/records1000目录和对应label CSV
    csv_path = os.path.join(datapath, "ptbxl_database.csv")
    label_df = pd.read_csv(csv_path)
    records = {}
    labels = {}
    for _, row in label_df.iterrows():
        rec_id = row['ecg_id']
        rec_path = os.path.join(datapath, row['filename_lr'])
        record = wfdb.rdrecord(rec_path)
        records[rec_id] = record.p_signal.T  # (channels, samples)
        labels[rec_id] = row['scp_codes']
    return records, labels

def load_cpsc2020_ecg(datapath):
    """
    读取CPSC2020 Challenge数据和标签。
    """
    import scipy.io
    records = {}
    labels = {}
    # 假设每个.mat为一条记录，标签见ref.csv
    label_path = os.path.join(datapath, "ref.csv")
    label_df = pd.read_csv(label_path)
    for _, row in label_df.iterrows():
        rec_no = row['record']
        label = row['label']
        matfile = os.path.join(datapath, f"{rec_no}.mat")
        if os.path.exists(matfile):
            matdata = scipy.io.loadmat(matfile)
            records[rec_no] = matdata['ecg']
            labels[rec_no] = label
    return records, labels

def load_dataset(name, datapath):
    if name == 'MIMIC':
        return load_mimic_ecg(datapath)
    elif name == 'PTBXL':
        return load_ptbxl_ecg(datapath)
    elif name == 'CPSC2020':
        return load_cpsc2020_ecg(datapath)
    else:
        raise ValueError(f"Unsupported dataset: {name}")