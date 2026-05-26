import hmac
import hashlib
import json

class DigitalCoProcessorFirewall:
    def __init__(self, secret_key: bytes):
        # Secret cryptographic key shared ONLY between your local controller and the co-processor
        self.__secret_key = secret_key

        # Strict hardware constraints that CANNOT be overwritten by network commands
        self.SAFE_PRESSURE_MIN = 40.0
        self.SAFE_PRESSURE_MAX = 90.0

    def verify_and_parse_command(self, raw_packet: str, signature: str) -> dict:
        """
        Verifies that the command packet actually came from you and hasn't been altered by a hacker.
        Uses HMAC-SHA256 for cryptographic authentication.
        """
        # Validate signature integrity
        computed_sig = hmac.new(self.__secret_key, raw_packet.encode(), hashlib.sha256).hexdigest()

        if not hmac.compare_digest(computed_sig, signature):
            print("[SECURITY WARNING] Cryptographic signature mismatch! Dropping packet.")
            return {"status": "REJECTED", "reason": "AUTH_FAILURE"}

        # Parse the verified command payload
        command = json.loads(raw_packet)
        print(f"[SECURE INFO] Packet verified successfully. Intent: {command.get('action')}")

        # Hardcoded Defensive Verification (Sanity Check)
        if command.get("action") == "SET_PUMP_PRESSURE":
            target_pressure = command.get("value", 0.0)
            if not (self.SAFE_PRESSURE_MIN <= target_pressure <= self.SAFE_PRESSURE_MAX):
                print(f"[ATTACK DEFLECTED] Requested pressure {target_pressure} exceeds hardware bounds!")
                return {"status": "REJECTED", "reason": "HARDWARE_GUARD_VIOLATION"}

        return {"status": "APPROVED", "payload": command}

# --- LOCAL SIMULATED TESTING ---
# Setting up our secure environment
SHARED_KEY = b"cybernetic_core_encryption_key_2026"
firewall = DigitalCoProcessorFirewall(SHARED_KEY)

# 1. A valid, securely signed command sent by you to alter pump parameters
valid_payload = '{"action": "SET_PUMP_PRESSURE", "value": 75.0}'
valid_signature = hmac.new(SHARED_KEY, valid_payload.encode(), hashlib.sha256).hexdigest()

print("--- Testing Valid Command ---")
result_1 = firewall.verify_and_parse_command(valid_payload, valid_signature)

# 2. A malicious exploit payload sent by an attacker trying to over-pressurize the loop
attack_payload = '{"action": "SET_PUMP_PRESSURE", "value": 250.0}'
# Attacker guesses a fake signature or intercepts without the key
fake_signature = "da39a3ee5e6b4b0d3255bfef95601890afd80709"

print("\n--- Testing Malicious Attack Packet ---")
result_2 = firewall.verify_and_parse_command(attack_payload, fake_signature)
