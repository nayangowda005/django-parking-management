from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, start_time: int, end_time: int) -> int:
        pass


class HourlyPricing(PricingStrategy):
    def __init__(self, rate_per_hr: int = 20):
        self.rate_per_hr = rate_per_hr

    def calculate(self, start_time: int, end_time: int) -> int:
        duration = max(1, end_time - start_time)
        return duration * self.rate_per_hr


class FlatPricing(PricingStrategy):
    def __init__(self, flat_rate: int = 50):
        self.flat_rate = flat_rate

    def calculate(self, start_time: int, end_time: int) -> int:
        return self.flat_rate
