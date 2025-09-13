class BrakeSystem:
    """سیستم ترمز ساده"""

    def __init__(self):
        self.applied = False

    def apply(self):
        self.applied = True
        print("ترمز فعال شد!")

    def release(self):
        self.applied = False
        print("ترمز آزاد شد!")

    def is_applied(self):
        return self.applied


if __name__ == "__main__":
    brake = BrakeSystem()
    print("وضعیت اولیه ترمز:", brake.is_applied())
    brake.apply()
    print("وضعیت ترمز بعد از apply():", brake.is_applied())
    brake.release()
    print("وضعیت ترمز بعد از release():", brake.is_applied())
