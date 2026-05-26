import math
import threading
import time
from typing import Dict

class CompleteCyberneticEngine:
    def __init__(self, config: dict):
        self.lock = threading.Lock()
        self.is_operational = True
        self.timestamp_start = time.time()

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
        self.metabolic_waste_grams = 0.002
        self.waste_threshold = config["BIOLOGY"]["WASTE_PURGE_THRESHOLD"]
        self.cellular_atp_production = 100.0
        self.neural_firing_rate_hz = config["BIOLOGY"]["BASE_FIRING_RATE_HZ"]
        self.neuro_health_index = 1.0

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
            # 1. Oxygen Saturation Simulation
            if self.flow_rate < 48.0:
                self.brain_oxygen_saturation = max(0.0, self.brain_oxygen_saturation - 2.0)
            else:
                self.brain_oxygen_saturation = min(100.0, self.brain_oxygen_saturation + 0.8)

            # 2. Glucose Metabolism Simulation
            glucose_consumption = 0.01 * (self.neural_firing_rate_hz / 30.0) ** 1.3
            glucose_delivery = 0.012 * (self.flow_rate / 100.0)
            self.brain_glucose_mg_dl += (glucose_delivery - glucose_consumption) * 8
            self.brain_glucose_mg_dl = max(0.0, min(150.0, self.brain_glucose_mg_dl))

            # 3. Waste & pH Balance Simulation
            self.metabolic_waste_grams += 0.003
            self.blood_ph = 7.40 - (self.metabolic_waste_grams * 1.2)

            # 4. ATP Production
            if self.brain_oxygen_saturation > 85.0 and 7.35 <= self.blood_ph <= 7.45:
                self.cellular_atp_production = min(100.0, self.cellular_atp_production + 2.0)
            else:
                self.cellular_atp_production = max(0.0, self.cellular_atp_production - 3.5)

            # 5. Health Decay Checks
            if self.cellular_atp_production < 50.0 or self.blood_ph < 7.20:
                self.neuro_health_index = max(0.0, self.neuro_health_index - 0.05)
                self.neural_firing_rate_hz = max(5.0, self.neural_firing_rate_hz - 1.5)

            # Active Waste Purge Trigger
            if self.metabolic_waste_grams >= self.waste_threshold:
                self.metabolic_waste_grams -= (self.metabolic_waste_grams * 0.85)

            if self.neuro_health_index <= 0.0 or self.brain_oxygen_saturation <= 0.0:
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
