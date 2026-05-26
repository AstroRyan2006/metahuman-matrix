import math
import threading
import time
from typing import Dict
from cybernetic_matrix.modules.chemistry import BiomimeticBlood
from cybernetic_matrix.modules.neurogenesis import NeurogenesisMatrix
from cybernetic_matrix.modules.fuel_cell import EnzymaticFuelCell

class CompleteCyberneticEngine:
    def __init__(self, config: dict):
        self.lock = threading.Lock()
        self.is_operational = True
        self.timestamp_start = time.time()
        self.power_grid = EnzymaticFuelCell()
        self.kinetic_load = 0.0 # Will be updated by the physics loop

        # Hydraulics
        self.vascular_resistance = config["CHASSIS"]["VASCULAR_RESISTANCE"]
        self.pump_pressure = config["CHASSIS"]["START_PUMP_PRESSURE"]
        self.suction_vacuum = config["CHASSIS"]["START_SUCTION_VACUUM"]
        self.fluid_viscosity = config["CHASSIS"]["FLUID_VISCOSITY"]
        self.flow_rate = 0.0

        # Biology & Neurology
        self.brain_oxygen_saturation = config["BIOLOGY"]["START_O2_SAT"]
        self.brain_glucose_mg_dl = config["BIOLOGY"]["START_GLUCOSE_MG_DL"]
        self.blood_ph = config["BIOLOGY"]["START_PH"]
        self.blood = BiomimeticBlood() # Inject the engineered fluid
        self.metabolic_waste_grams = 0.002
        self.waste_threshold = config["BIOLOGY"]["WASTE_PURGE_THRESHOLD"]
        self.cellular_atp_production = 100.0
        self.neural_firing_rate_hz = config["BIOLOGY"]["BASE_FIRING_RATE_HZ"]
        self.neuro_health_index = 1.0
        self.stem_cells = NeurogenesisMatrix()

    def compute_hardware_hydraulics(self):
        with self.lock:
            delta_p = self.pump_pressure + self.suction_vacuum
            self.flow_rate = (delta_p / self.vascular_resistance) * (1.0 / self.fluid_viscosity)
            
            # Autonomic Reflex Compensation
            if self.flow_rate < 85.0 and self.neuro_health_index > 0.4:
                self.pump_pressure += 1.5
                self.suction_vacuum += 0.5
            elif self.flow_rate > 120.0:
                self.pump_pressure -= 1.0

    def compute_biological_lifecycle(self):
        with self.lock:
            # 1. Ask the engineered blood to drop oxygen based on current brain acidity
            o2_delivery = self.blood.compute_oxygen_release(self.blood_ph, self.flow_rate)
            self.brain_oxygen_saturation = min(100.0, self.brain_oxygen_saturation - 1.0 + o2_delivery)

            # =================================================================
            # 2. GLUCOSE METABOLISM & THE MACHINE TAX (FUEL CELL)
            # =================================================================
            # We massively increase base glucose delivery to survive sprint loads
            glucose_delivery = 0.5 * (self.flow_rate / 100.0)
            self.brain_glucose_mg_dl += glucose_delivery

            # THE THEFT: The mechanical fuel cell strips electrons from the blood first
            stolen_for_battery = self.power_grid.compute_thermodynamics(self.kinetic_load, self.brain_glucose_mg_dl)
            self.brain_glucose_mg_dl -= stolen_for_battery

            # THE BRAIN: Tries to survive on whatever sugar the machine left behind
            glucose_consumption = 0.02 * (self.neural_firing_rate_hz / 30.0) ** 1.3
            self.brain_glucose_mg_dl -= glucose_consumption

            self.brain_glucose_mg_dl = max(0.0, min(150.0, self.brain_glucose_mg_dl))

            # =================================================================
            # 3. WASTE GENERATION & NANOBOT CLEARANCE
            # =================================================================
            self.metabolic_waste_grams += 0.004 # Brain creates garbage
            cleared_waste = self.blood.compute_nanobot_clearance(self.metabolic_waste_grams)
            self.metabolic_waste_grams -= cleared_waste # Nanobots eat it

            # Update pH based on remaining uncleared waste
            self.blood_ph = 7.40 - (self.metabolic_waste_grams * 1.5)

            # =================================================================
            # 4. ATP PRODUCTION
            # =================================================================
            if self.brain_oxygen_saturation > 85.0 and 7.35 <= self.blood_ph <= 7.45:
                self.cellular_atp_production = min(100.0, self.cellular_atp_production + 2.0)
            else:
                self.cellular_atp_production = max(0.0, self.cellular_atp_production - 3.5)

            # =================================================================
            # 5. IMMORTALITY PROTOCOL (SYNAPTIC MIRRORING)
            # =================================================================
            # Execute RAID 1: Copy memory to new stem cell, then kill the old one
            regen_data = self.stem_cells.execute_synaptic_mirroring(self.neural_firing_rate_hz)

            # If the BCI fails the data transfer and a tumor forms, brain health crashes
            if regen_data["tumor_mass"] > 0.5:
                self.tumor_warning = True
                self.neuro_health_index -= 1.0
            else:
                self.tumor_warning = False
                # If mass is conserved (net change is 0 or better), heal the brain
                if regen_data["mass_fluctuation"] >= 0:
                    self.neuro_health_index = min(100.0, self.neuro_health_index + 0.5)

            # =================================================================
            # 6. ULTIMATE DEATH STATES (UPDATED)
            # =================================================================
            # The system now dies if tissue rots, oxygen fails, OR the battery runs dry.
            if self.neuro_health_index <= 0.0 or self.brain_oxygen_saturation <= 0.0 or self.power_grid.chassis_battery_percent <= 0.0:
                self.is_operational = False

    def get_telemetry_snapshot(self) -> dict:
        with self.lock:
            return {
                "o2": self.brain_oxygen_saturation,
                "glucose": self.brain_glucose_mg_dl,
                "atp": self.cellular_atp_production,
                "ph": self.blood_ph,
                "flow": self.flow_rate,
                "pump": self.pump_pressure,
                "firing": self.neural_firing_rate_hz,
                "operational": self.is_operational
            }
