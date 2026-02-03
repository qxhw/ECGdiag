import argparse
from ecgdiag.data_adapters.dataset_loaders import load_dataset
from ecgdiag.diagnostics.plugin_base import PluginFactory
from ecgdiag.utils.signal_tools import preprocess_ecg
import numpy as np

def run_diagnosis(signal, fs=500):
    result_texts = []
    for plugin in PluginFactory.get_plugins():
        r, info = plugin.diagnose(signal, fs)
        result_texts.append(f"{plugin.name}: {r}")
    return "; ".join(result_texts)

def main():
    parser = argparse.ArgumentParser(description="ECGdiag - Multi-dataset ECG auto diagnosis")
    parser.add_argument('--dataset', type=str, choices=['MIMIC', 'PTBXL', 'CPSC2020'], required=True)
    parser.add_argument('--datapath', type=str, required=True)
    parser.add_argument('--mode', type=str, default='gui', choices=['gui', 'cli'])
    args = parser.parse_args()
    records, labels = load_dataset(args.dataset, args.datapath)
    first_key = next(iter(records))
    signal = records[first_key]
    signal = preprocess_ecg(signal)
    fs = 500  # 可自动获取
    diagnosis = run_diagnosis(signal, fs)
    print(f"诊断结果：{diagnosis}")
    # --- GUI展示 ---
    if args.mode == "gui":
        from ecgdiag.gui.app import ECGDiagApp
        app = ECGDiagApp(ecg_record=signal, diagnosis=diagnosis)
        app.show_diagnosis(diagnosis)
        app.mainloop()

if __name__ == "__main__":
    main()