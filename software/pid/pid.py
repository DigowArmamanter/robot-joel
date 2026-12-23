class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, limit=None):
        self.limit = limit
        self.kp, self.ki, self.kd = kp, ki, kd
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        integral = self.integral + error * dt
        d = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error
        out = self.kp * error + self.ki * integral + self.kd * d
        if self.limit is None:
            self.integral = integral
            return out
        sat = max(-self.limit, min(self.limit, out))
        if sat == out:  # integral hanya disimpan jika tidak jenuh
            self.integral = integral
        return sat
