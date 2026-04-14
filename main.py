import matplotlib.pyplot as plt

class FuzzyGateController:
    def __init__(self, initial_rate=110, delta_packets=10):
        self.rate = initial_rate
        self.delta_packets = delta_packets
        self.history = [initial_rate]

    def get_m_low(self, rate):
        if rate <= 80:
            return 1.0
        elif rate >= 100:
            return 0.0
        else:
            return (100 - rate) / 20

    def get_m_high(self, rate):
        if rate <= 100:
            return 0.0
        elif rate >= 120:
            return 1.0
        else:
            return (rate - 100) / 20

    def step(self):
        m_low = self.get_m_low(self.rate)
        m_high = self.get_m_high(self.rate)

        self.rate = self.rate + (m_low * self.delta_packets) - (m_high * self.delta_packets)
        self.history.append(self.rate)
        return self.rate

controller = FuzzyGateController(initial_rate=140, delta_packets=10)

for _ in range(30):
    controller.step()


plt.figure(figsize=(10, 5))
plt.plot(controller.history, 'b-o', label='Поточна швидкість (rate)')
plt.axhline(y=100, color='r', linestyle='--', label='Цільова зона (100)')
plt.fill_between(range(len(controller.history)), 80, 120, color='gray', alpha=0.1, label='Зона регулювання')

plt.title("Робота нечіткого контролера шлюзу (QoS)")
plt.xlabel("Час (секунди)")
plt.ylabel("Швидкість (пакетів/сек)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()