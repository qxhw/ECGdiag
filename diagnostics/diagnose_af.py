import neurokit2 as nk
from .plugin_base import ECGDiagnosisPlugin, PluginFactory

class AFibPlugin(ECGDiagnosisPlugin):
    name = "Atrial Fibrillation"
    def diagnose(self, signal, fs):
        try:
            # 简化AF检出策略：R-R间歇高度波动（不是临床标准，仅为自动化例子）
            leads = signal if len(signal.shape) == 1 else signal[0]
            rpeaks = nk.ecg_findpeaks(leads, sampling_rate=fs)['ECG_R_Peaks']
            rr_intervals = np.diff(rpeaks) / fs
            if np.std(rr_intervals) > 0.15 and len(rpeaks) > 10:
                return ("可能房颤", {"std_rr": np.std(rr_intervals)})
        except Exception as e:
            return ("房颤检测失败", {"error": str(e)})
        return ("未见房颤", {})

PluginFactory.register(AFibPlugin)