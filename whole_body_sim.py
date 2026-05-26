import hmac
import hashlib
import json
import time
import math
import threading
from typing import Dict, Tuple

class CompleteCyberneticMatrix:
    def __init__(self, secret_key: bytes):
        self.secret_key = secret_key
        self.is_operational = True
        self.lock = threading.Lock()

        # --- PLANE 1: PHYSICAL HARDWARE & HYDRAULICS ---
        self.chassis_height_meters = 1.75
        self.vascular_resistance = 1.35
        self.pump_pressure = 55.0         # mmHg (Push)
        self.suction_vacuum = 10.0        # mmHg (Pull)
        self.fluid_viscosity = 0.85
        self.flow_rate = 0.0

        # --- PLANE 2: METABOLIC BIOCHEMISTRY ---
        self.brain_oxygen_saturation = 100.0   # %
        self.brain_glucose_mg_dl = 90.0        # mg/dL
        self.cellular_atp_production = 100.0    # % efficiency
        self.blood_ph = 7.40                   # Strict homeostatic target: 7.35 - 7.45
        self.metabolic_waste_grams = 0.002

        # --- PLANE 3: NEUROLOGY & SIGNALS ---
        self.neural_firing_rate_hz = 30.0
        self.neuro_health_index = 1.0

    def run_hardware_hydraulics_loop(self):
        """THREAD 1: Simulates continuous physical fluid dynamics and pump adjustments."""
        while self.is_operational:
            with self.lock:
                # Delta P = Push + Pull
                delta_p = self.pump_pressure + self.suction_vacuum
                # Flow Rate equation: Q = Delta P / R
                self.flow_rate = (delta_p / self.vascular_resistance) * (1.0 / self.fluid_viscosity)

                # Autonomic Baroreflex: Adjust hardware dynamically if biology is starving
                if self.flow_rate < 85.0 and self.neuro_health_index > 0.4:
                    self.pump_pressure += 1.5
                    self.suction_vacuum += 0.5
                elif self.flow_rate > 120.0:
                    self.pump_pressure -= 1.0

            time.sleep(0.1)

    def run_biology_neuro_loop(self):
        """THREAD 2: Simulates cellular life, ATP synthesis, pH drifts, and metabolic consumption."""
        while self.is_operational:
            with self.lock:
                # 1. Oxygen tracking based on flow velocity
                if self.flow_rate < 48.0:
                    self.brain_oxygen_saturation = max(0.0, self.brain_oxygen_saturation - 2.0)
                else:
                    self.brain_oxygen_saturation = min(100.0, self.brain_oxygen_saturation + 0.8)

                # 2. Metabolic consumption scaling non-linearly with neural firing frequency
                glucose_consumption = 0.01 * (self.neural_firing_rate_hz / 30.0) ** 1.3
                glucose_delivery = 0.012 * (self.flow_rate / 100.0)
                self.brain_glucose_mg_dl = max(0.0, min(150.0, self.brain_glucose_level_mg_dl_calc(glucose_delivery, glucose_consumption)))

                # 3. Waste accumulation impacts pH balance (Acidosis simulation)
                self.metabolic_waste_grams += 0.003
                # More waste = more acidic (lower pH)
                self.blood_ph = 7.40 - (self.metabolic_waste_grams * 1.2)

                # 4. ATP Energy Currency production calculation
                if self.brain_oxygen_saturation > 85.0 and 7.35 <= self.blood_ph <= 7.45:
                    self.cellular_atp_production = min(100.0, self.cellular_atp_production + 2.0)
                else:
                    # Lack of O2 or severe acidosis collapses ATP yields
                    self.cellular_atp_production = max(0.0, self.cellular_atp_production - 3.5)

                # 5. Evaluate overall neurological tissue integrity
                if self.cellular_atp_production < 50.0 or self.blood_ph < 7.20:
                    self.neuro_health_index = max(0.0, self.neuro_health_index - 0.05)
                    self.neural_firing_rate_hz = max(5.0, self.neural_firing_rate_hz - 1.5)

                # Active compartment purge mechanism if filters are functional
                if self.metabolic_waste_grams >= 0.030:
                    purged = self.metabolic_waste_grams * 0.85
                    self.metabolic_waste_grams -= purged

            if self.neuro_health_index <= 0.0 or self.brain_oxygen_saturation <= 0.0:
                print("\n[FATAL] Irreversible cellular breakdown detected. Living member flatlined.")
                self.is_operational = False

            time.sleep(0.15)

    def brain_glucose_level_mg_dl_calc(self, delivery, consumption):
        return self.brain_glucose_mg_dl + (delivery - consumption) * 8

    def inject_network_command(self, raw_packet: str, signature: str):
        """THREAD 3 INTERRUPT: Cryptographic firewall processing external intents."""
        computed_sig = hmac.new(self.secret_key, raw_packet.encode(), hashlib.sha256).hexdigest()

        if not hmac.compare_digest(computed_sig, signature):
            print("\n[FIREWALL ALERT] Cryptographic signature validation failed! Dropping packet.")
            return

        payload = json.loads(raw_packet)
        with self.lock:
            if payload.get("action") == "SET_PUMP_PRESSURE":
                val = float(payload.get("value", 0.0))
                if 30.0 <= val <= 85.0:
                    print(f"\n[CO-PROCESSOR APPROVED] Resetting core pump pressure variable to: {val} mmHg")
                    self.pump_pressure = val
                else:
                    print(f"\n[FIREWALL BLOCKED] Action parameter value ({val}) out of safe boundaries.")

    def run_telemetry_logger(self):
        """Main thread monitoring output maps."""
        tick = 0
        while self.is_operational and tick < 10:
            with self.lock:
                print(f"\n==================== SYSTEM MATRIX TICK {tick:02d} ====================")
                print(f"[BIOLOGY] O2 Sat: {self.brain_oxygen_saturation:.1f}% | Glucose: {self.brain_glucose_mg_dl:.1f}mg/dL | Cellular ATP: {self.cellular_atp_production:.1f}% | pH: {self.blood_ph:.2f}")
                print(f"[CHASSIS] Fluid Flow: {self.flow_rate:.1f}mL/s | Pump Force: {self.pump_pressure:.1f}mmHg | Vacuum: {self.suction_vacuum:.1f}mmHg | Firing Rate: {self.neural_firing_rate_hz:.1f}Hz")
            tick += 1
            time.sleep(0.3)

# --- SYSTEMS RUNTIME SETUP ---
if __name__ == "__main__":
    SEC_KEY = b"rayen_fully_concurrent_cybernetic_core_2026"
    matrix = CompleteCyberneticMatrix(SEC_KEY)

    # Instantiate asynchronous background processing environments
    hardware_thread = threading.Thread(target=matrix.run_hardware_hydraulics_loop, daemon=True)
    biology_thread = threading.Thread(target=matrix.run_biology_neuro_loop, daemon=True)

    # Launch parallel computation loops simultaneously
    hardware_thread.start()
    biology_thread.start()

    # Let the loops generate parallel baseline telemetry streams
    time.sleep(0.4)

    # Scenario: An unauthorized network execution packet strikes mid-operation
    attack_payload = '{"action": "SET_PUMP_PRESSURE", "value": 160.0}'
    matrix.inject_network_command(attack_payload, "invalid_spoofed_signature_string")

    # Run the foreground logging monitor until lifecycle wrap up
    matrix.run_telemetry_logger()
    matrix.is_operational = False
    hardware_thread.join()
    biology_thread.join()
    print("\n======================================================================")
    print(" Complete concurrent simulation execution shut down successfully.")
    print("======================================================================")
