class SignalBus:
    def __init__(self):
        self.listeners = {}

    # Подписаться на сигналы self.signal_bus.subscribe("scan_complete", self.on_scan_complete)
    def subscribe(self, signal_name, callback):
        if signal_name not in self.listeners:
            self.listeners[signal_name] = []
        self.listeners[signal_name].append(callback)

    # self.signal_bus.emit(
    #     "scan_complete",
    #     viruses=1
    # )
    def emit(self, signal_name, **kwargs):
        if signal_name in self.listeners:
            for callback in self.listeners[signal_name]:
                callback(**kwargs)
