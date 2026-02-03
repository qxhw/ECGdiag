import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ECGDiagApp(tk.Tk):
    def __init__(self, ecg_record=None, diagnosis=None):
        super().__init__()
        self.title('ECGdiag')
        self.geometry('350x700')
        self.ecg_record = ecg_record
        self.diagnosis = diagnosis
        self.create_widgets()
        if ecg_record is not None:
            self.draw_waveform(ecg_record)

    def create_widgets(self):
        self.lbl_title = ttk.Label(self, text="ECGdiag", font=("Arial", 18))
        self.lbl_title.pack(pady=10)
        self.frm_wave = ttk.Frame(self)
        self.frm_wave.pack(fill=tk.BOTH, expand=True)
        self.frm_diag = ttk.LabelFrame(self, text="诊断结果")
        self.frm_diag.pack(fill=tk.X, pady=10)
        self.lbl_diag = ttk.Label(self.frm_diag, text="请载入数据进行分析。", font=("Arial", 12))
        self.lbl_diag.pack()
        # 后续可添加“导入”、“分析”等按钮

    def draw_waveform(self, signal, fs=500):
        fig = Figure(figsize=(3.2, 4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(signal[0] if len(signal.shape) > 1 else signal)
        ax.set_title("ECG 波形")
        ax.get_xaxis().set_visible(False)
        ax.get_yaxis().set_visible(False)
        canvas = FigureCanvasTkAgg(fig, master=self.frm_wave)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        # 可在波形上高亮诊断点或R波等

    def show_diagnosis(self, diag_text):
        self.lbl_diag["text"] = diag_text

# 使用方法：ECGDiagApp(record, "诊断结果文本").mainloop()