import threading

class BiomimeticBlood:
    """
    Engineered Metahuman Fluid.
    Balances mechanical pump survivability with biological nutrient delivery.
    """
    def __init__(self):
        self.lock = threading.Lock()
        
        # The exact "Goldilocks" matrix you discovered
        self.coagulation_factor = 0.34
        self.rbc_armor_rigidity = 0.58
        self.nanobot_aggression = 0.21
        
        self.pump_clot_resistance = 1.0

    def compute_oxygen_release(self, local_tissue_ph: float, mechanical_flow_rate: float) -> float:
        """
        Simulates the pH-Responsive Hydrogel (The hacked Bohr Effect).
        If the brain works hard (pH drops), the armor physically swells to release oxygen.
        """
        with self.lock:
            base_release = (mechanical_flow_rate / 100.0) * 1.5
            
            # Brain is active and producing acidic CO2
            if local_tissue_ph < 7.39: 
                if self.rbc_armor_rigidity > 0.70:
                    # FAILURE: Armor is too stiff. It refuses to swell. Brain suffocates.
                    return base_release * 0.2 
                else:
                    # SUCCESS: Armor detects acid, swells, and floods tissue with O2.
                    return base_release * 2.5 
            
            # Brain is resting, armor stays tightly closed to survive the pump blades
            return base_release

    def compute_nanobot_clearance(self, current_waste: float) -> float:
        """
        Synthetic Trojan-Horse macrophages eating misfolded proteins.
        Replaces the human immune system.
        """
        with self.lock:
            # The nanobots constantly eat biological garbage based on their programmed aggression
            clearance_capacity = self.nanobot_aggression * 0.04
            return min(current_waste, clearance_capacity)
