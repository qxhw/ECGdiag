class ECGDiagnosisPlugin:
    """诊断算法基类。所有诊断插件需继承并实现 diagnose(signal, fs) 接口"""
    name = "BasePlugin"
    def diagnose(self, signal, fs):
        """
        参数:
            signal: numpy.ndarray (channels, samples)
            fs: 采样率（Hz）
        返回:
            (diagnosis_result, diagnosis_evidence)
        """
        raise NotImplementedError

class PluginFactory:
    registry = {}
    @staticmethod
    def register(plugin_cls):
        PluginFactory.registry[plugin_cls.name] = plugin_cls()
    @staticmethod
    def get_plugins():
        return list(PluginFactory.registry.values())