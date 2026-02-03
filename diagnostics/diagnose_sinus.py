import neurokit2 as nk
from .plugin_base import ECGDiagnosisPlugin, PluginFactory

class SinusRhythmPlugin(ECGDiagnosisPlugin):
    name = "Sinus Rhythm"
    def diagnose(self, signal, fs):
        # 支持单通道 ECG
        leads = signal if len(signal.shape) == 1 else signal[0]
        try:
            rpeaks = nk.ecg_findpeaks(leads, sampling_rate=fs)['ECG_R_Peaks']
            rate = nk.ecg_rate(rpeaks, sampling_rate=fs)
            mean_hr = rate.mean()
            if 60 <= mean_hr <= 100:
                return ("窦性心律(正常)", {"mean_hr": mean_hr, "beats": len(rpeaks)})
            elif mean_hr < 60:
                return ("窦性心动过缓", {"mean_hr": mean_hr, "beats": len(rpeaks)})
            elif mean_hr > 100:
                return ("窦性心动过速", {"mean_hr": mean_hr, "beats": len(rpeaks)})
        except Exception as e:
            return ("窦性失常检测失败", {"error": str(e)})
        return ("无法判断", {})

PluginFactory.register(SinusRhythmPlugin)