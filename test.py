import time

class AdvancedCyberneticChassis:
    def __init__(self):
        # Baseline fluid mechanics
        self.pump_pressure = 65.0       # mmHg (Push force)
        self.suction_vacuum = 5.0       # mmHg (Pull force)
        self.fluid_viscosity = 1.0      # PFC custom fluid index
        self.vascular_resistance = 1.2   # Mesh structure friction

        # System health states
        self.brain_oxygen_level = 100.0  # Percentage
        self.metabolic_waste = 0.0      # Accumulated toxins (grams)
        self.system_active = True

        # New Compartment: Synthetic Bio-Filter
        self.filter_active = True
        self.filter_efficiency = 0.85   # 85% waste clearance capacity
        self.waste_capacity_threshold = 0.0300  # Trigger purge at 0.03g

    def calculate_delta_pressure(self):
        return self.pump_pressure + self.suction_vacuum

    def update_fluid_dynamics(self):
        delta_p = self.calculate_delta_pressure()
        flow_rate = (delta_p / self.vascular_resistance) * (1 / self.fluid_viscosity)

        if flow_rate < 40.0:
            print("[WARN] Flow rate critical! Ischemia imminent.")
            self.brain_oxygen_level -= 5.0
        elif delta_p > 110.0:
            print("[CRITICAL] Hydrostatic pressure anomaly! Vascular shearing risk.")
            self.brain_oxygen_level -= 10.0
        else:
            self.brain_oxygen_level = min(100.0, self.brain_oxygen_level + 2.0)

        # Standard metabolic waste generation per tick
        self.metabolic_waste += 0.0050

    def trigger_bio_filter_purge(self):
        """
        Implements Rayen's custom organ compartment workaround.
        Cleans the synthetic blood loop via enzymatic/nanoparticle filtering.
        """
        print(f"[ACTION] Metabolic waste threshold breached ({self.metabolic_waste:.4f}g).")
        print("         Engaging Nanoparticle Scavengers & Bio-Filter Compartment...")

        cleared_waste = self.metabolic_waste * self.filter_efficiency
        self.metabolic_waste -= cleared_waste

        print(f"[SUCCESS] Filter cycle complete. Cleared {cleared_waste:.4f}g of toxic proteins.")

    def run_lifecycle_tick(self):
        if self.brain_oxygen_level <= 0:
            print("[FATAL] Neuro-electrical system collapsed. Session terminated.")
            self.system_active = False
            return

        self.update_fluid_dynamics()

        # Check if the filtering compartment needs to execute a purge cycle
        if self.metabolic_waste >= self.waste_capacity_threshold and self.filter_active:
            self.trigger_bio_filter_purge()

        print(f"Status -> Oxygen: {self.brain_oxygen_level:.1f}% | Waste Reservoir: {self.metabolic_waste:.4f}g")

# Execution loop scaled to 12 ticks to witness the automated purge cycle
chassis = AdvancedCyberneticChassis()
for tick in range(12):
    print(f"\n--- System Tick {tick} ---")
    chassis.run_lifecycle_tick()
    time.sleep(0.1)
