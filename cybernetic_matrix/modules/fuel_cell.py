import threading

class EnzymaticFuelCell:
    """
    Strips electrons from biological glucose to recharge the mechanical chassis battery.
    A zero-sum thermodynamic loop between machine and biology.
    """
    def __init__(self):
        self.lock = threading.Lock()
        self.chassis_battery_percent = 100.0
        self.conversion_efficiency = 0.85 # Energy lost as heat during chemical stripping

    def compute_thermodynamics(self, kinetic_thrust_n: float, current_glucose_mg_dl: float) -> float:
        """
        Calculates battery drain from movement and steals glucose to compensate.
        Returns the exact amount of glucose stolen from the brain.
        """
        with self.lock:
            # 1. Movement drains the battery (Thrust -> Electrical Cost)
            # 6000N sprint drains the battery rapidly
            battery_drain = (kinetic_thrust_n / 1000.0) * 1.5 
            self.chassis_battery_percent -= battery_drain

            # 2. The Fuel Cell steals glucose to recharge
            glucose_stolen = 0.0
            
            if self.chassis_battery_percent < 100.0:
                # The harder the battery is drained, the more aggressively it steals sugar
                deficit = 100.0 - self.chassis_battery_percent
                
                # It can only steal what is available in the blood
                glucose_stolen = min(current_glucose_mg_dl * 0.3, deficit * 0.5)

                # Convert stolen biological sugar into mechanical electrical charge
                recharge = glucose_stolen * self.conversion_efficiency
                self.chassis_battery_percent = min(100.0, self.chassis_battery_percent + recharge)

            self.chassis_battery_percent = max(0.0, self.chassis_battery_percent)
            
            return glucose_stolen
