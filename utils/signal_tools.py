import neurokit2 as nk

def preprocess_ecg(signal, fs=500):
    """常用预处理：滤波、归一化、去噪声"""
    cleaned = nk.ecg_clean(signal, sampling_rate=fs)
    return cleaned