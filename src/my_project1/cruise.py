class CruiseControl:
    """Basic Cruise Control system"""
    def __init__(self):
        self.speed = 0
        self.active = False

    def set_speed(self, speed):
        self.speed = speed
        self.active = True

    def deactivate(self):
        self.active = False

    def is_active(self):
        return self.active


class AdaptiveCruiseControl(CruiseControl):
    """Adaptive Cruise Control system"""
    def __init__(self):
        super().__init__()
        self.safe_distance = 0
        self.car_ahead_distance = None

    def adjust_distance(self, car_ahead_distance):
        self.car_ahead_distance = car_ahead_distance
        if car_ahead_distance < self.safe_distance:
            self.speed = max(0, self.speed - 10)
