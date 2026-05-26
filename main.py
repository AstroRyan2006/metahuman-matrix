import json
import time
import threading
import hmac
import hashlib
from cybernetic_matrix.modules.engine import CompleteCyberneticEngine
from cybernetic_matrix.modules.firewall import DigitalCoProcessorFirewall

def load_system_config() -> dict:
    with open("cybernetic_matrix/config.json", "r") as f:
        return json.load(f)

def hardware_loop(engine):
    while engine.is_operational:
        engine.compute_hardware_hydraulics()
        time.sleep(0.1)

def biology_loop(engine):
    while engine.is_operational:
        engine.compute_biological_lifecycle()
        time.sleep(0.15)

def draw_visual_ascii_graph(label: str, value: float, max_val: float, unit: str, color_code: str):
    """Generates real-time visual loading bars to simulate a telemetry console dashboard."""
    bar_length = 20
    filled_length = int(round(bar_length * value / max_val))
    filled_length = max(0, min(bar_length, filled_length)) # Constraint checks
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    print(f"{label:<15} [\033[{color_code}m{bar}\033[0m] {value:>6.1f} {unit}")

if __name__ == "__main__":
    config = load_system_config()
    engine = CompleteCyberneticEngine(config)
    firewall = DigitalCoProcessorFirewall(config["SECURITY"])

    # Launch Parallel Concurrent Environments
    t1 = threading.Thread(target=hardware_loop, args=(engine,), daemon=True)
    t2 = threading.Thread(target=biology_loop, args=(engine,), daemon=True)
    t1.start()
    t2.start()

    time.sleep(0.3)
    
    # Network Layer Attack Scenario Simulation Block
    print("\n[NETWORK PORT] Incoming Remote Command Connection Detected...")
    attack_packet = '{"action": "SET_PUMP_PRESSURE", "value": 160.0}'
    is_secure, res = firewall.verify_and_parse_packet(attack_packet, "malicious_spoofed_hash")
    if not is_secure:
        print(f"\033[91m[FIREWALL DROP]\033[0m {res['error']}\n")

    # Interactive Main Execution Display Loop
    tick = 0
    try:
        while engine.is_operational and tick < 8:
            data = engine.get_telemetry_snapshot()
            
            print(f"==================== SYSTEM MATRIX MONITOR: TICK {tick:02d} ====================")
            draw_visual_ascii_graph("Oxygen Level", data["o2"], 100.0, "%", "92")
            draw_visual_ascii_graph("Cellular ATP", data["atp"], 100.0, "%", "94")
            draw_visual_ascii_graph("Blood pH", data["ph"] * 10, 80.0, "index", "93")
            draw_visual_ascii_graph("Fluid Flow", data["flow"], 150.0, "mL/s", "96")
            draw_visual_ascii_graph("Pump Pressure", data["pump"], 120.0, "mmHg", "95")
            print(f"----------------------------------------------------------------------")
            print(f"Neuro Firing Frequency: {data['firing']:.1f} Hz | Glucose Index: {data['glucose']:.1f} mg/dL\n")
            
            tick += 1
            time.sleep(0.4)
    finally:
        engine.is_operational = False
        t1.join()
        t2.join()
        print("[PROCESS END] Core engine pipeline clean exit. Status: OK")
