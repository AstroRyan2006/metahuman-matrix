import time

class RobustPIDController:
    """
    Calculates smooth, dampened adjustments for mechanical actuators 
    to prevent runaway feedback loops and over-pressurization.
    """
    def __init__(self, kp: float, ki: float, kd: float):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        
        self.previous_error = 0.0
        self.integral = 0.0
        self.last_time = time.time()

    def compute_adjustment(self, target_value: float, current_value: float) -> float:
        current_time = time.time()
        delta_time = current_time - self.last_time
        
        # Prevent division by zero on the first tick
        if delta_time <= 0.0:
            delta_time = 0.0001 

        # 1. Proportional (Present Error)
        error = target_value - current_value
        
        # 2. Integral (Past accumulated error - capped to prevent windup)
        self.integral += error * delta_time
        self.integral = max(-50.0, min(50.0, self.integral)) 
        
        # 3. Derivative (Future trajectory / rate of change)
        derivative = (error - self.previous_error) / delta_time

        # Calculate the final smooth mechanical adjustment
        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)

        # Store states for the next tick
        self.previous_error = error
        self.last_time = current_time

        return output
