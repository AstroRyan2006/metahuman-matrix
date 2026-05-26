import json
import time
import threading
from cybernetic_matrix.modules.engine import CompleteCyberneticEngine
from cybernetic_matrix.modules.firewall import DigitalCoProcessorFirewall
from cybernetic_matrix.modules.sensory import MetahumanSensoryArray
from cybernetic_matrix.modules.kinematics import RigidBodyKinematics
from cybernetic_matrix.modules.pid import RobustPIDController

def load_system_config() -> dict:
    with open("cybernetic_matrix/config.json", "r") as f:
        return json.load(f)

def hardware_loop(engine, physics):
    """The pump dynamically and safely adjusts to external G-Forces using PID."""
    # Initialize the PID with tuned parameters (P=0.5, I=0.1, D=0.3)
    pump_pid = RobustPIDController(kp=0.05, ki=0.02, kd=0.00)
    baseline_pressure = engine.config["CHASSIS"]["START_PUMP_PRESSURE"]

    while engine.is_operational:
        with physics.lock:
            g_force = physics.current_g_force

        # 1. Calculate the dynamic target pressure based on current gravity
        # If resting (1G), target is baseline. If 5G, target scales up safely.
        target_pressure = baseline_pressure + (max(0, g_force - 1.0) * 25.0)

        with engine.lock:
            # 2. Ask the PID controller exactly how much to adjust the pump this tick
            adjustment = pump_pid.compute_adjustment(target_pressure, engine.pump_pressure)

            # 3. Apply the smooth adjustment
            engine.pump_pressure += adjustment

            # 4. Hard safety guardrails (Prevent total vacuum or vessel explosion)
            engine.pump_pressure = max(30.0, min(180.0, engine.pump_pressure))

        engine.compute_hardware_hydraulics()
        time.sleep(0.1)

def biology_bci_loop(engine, bci):
    while engine.is_operational:
        bci.scan_environment()
        insights = bci.process_cognitive_offload()
        with engine.lock:
            engine.neural_firing_rate_hz = engine.config["BIOLOGY"]["BASE_FIRING_RATE_HZ"] + insights
        engine.compute_biological_lifecycle()
        time.sleep(0.15)

def physics_loop(engine, physics):
    last_time = time.time()
    while engine.is_operational:
        current_time = time.time()
        dt = current_time - last_time
        physics.compute_physics_step(dt)

        # Pass the physical thrust into the engine's power grid
        with engine.lock:
            engine.kinetic_load = physics.actuator_thrust_n

        last_time = current_time
        time.sleep(0.1)

def draw_visual_ascii_graph(label: str, value: float, max_val: float, unit: str, color_code: str):
    bar_length = 20
    filled_length = int(round(bar_length * value / max_val))
    filled_length = max(0, min(bar_length, filled_length))
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    print(f"{label:<17} [\033[{color_code}m{bar}\033[0m] {value:>7.1f} {unit}")

if __name__ == "__main__":
    config = load_system_config()
    engine = CompleteCyberneticEngine(config)
    engine.config = config
    bci = MetahumanSensoryArray()
    physics = RigidBodyKinematics()

    t1 = threading.Thread(target=hardware_loop, args=(engine, physics), daemon=True)
    t2 = threading.Thread(target=biology_bci_loop, args=(engine, bci), daemon=True)
    t3 = threading.Thread(target=physics_loop, args=(engine, physics))

    t1.start()
    t2.start()
    t3.start()

    time.sleep(0.2)
    print("\n[KINETIC OVERRIDE] Metahuman chassis initiating high-speed tactical sprint...\n")

    # Injecting 6000 Newtons of mechanical leg thrust (roughly equivalent to a high-performance motorcycle)
    physics.apply_thrust(6000.0)

    tick = 0
    try:
        while engine.is_operational and tick < 8:
            data = engine.get_telemetry_snapshot()

            with physics.lock:
                velocity_kmh = physics.velocity_m_s * 3.6 # Convert m/s to km/h for display
                g_force = physics.current_g_force
                thrust = physics.actuator_thrust_n

            print(f"==================== KINETIC MATRIX: TICK {tick:02d} ====================")
            print(f"EXTERNAL PHYSICS: Thrust: {thrust}N | \033[93mVelocity: {velocity_kmh:.1f} km/h\033[0m | \033[91mG-Force: {g_force:.2f} G\033[0m")
            print(f"----------------------------------------------------------------------")

            draw_visual_ascii_graph("Oxygen Level", data["o2"], 100.0, "%", "92")
            draw_visual_ascii_graph("Blood pH", data["ph"] * 10, 80.0, "idx", "93")
            draw_visual_ascii_graph("Core Pump", data["pump"], 150.0, "mmHg", "95")
            print(f"Cognitive: {data['firing']:.1f} Hz | Fluid Flow: {data['flow']:.1f} mL/s\n")

            tick += 1
            time.sleep(0.5)

            # Cut the engines mid-sprint to watch air drag decelerate the chassis
            if tick == 4:
                print(">>> ACTUATORS DISENGAGED. COASTING AGAINST AIR RESISTANCE. <<<")
                physics.apply_thrust(0.0)

    finally:
        engine.is_operational = False
        t1.join()
        t2.join()
        print("[PROCESS END] Physics simulation terminated.")
