import hmac
import hashlib
import json
from typing import Tuple

class DigitalCoProcessorFirewall:
    def __init__(self, config: dict):
        self.__secret_key = config["SECRET_KEY"].encode()
        self.SAFE_PRESSURE_MIN = config["SAFE_PRESSURE_MIN"]
        self.SAFE_PRESSURE_MAX = config["SAFE_PRESSURE_MAX"]

    def verify_and_parse_packet(self, raw_packet: str, signature: str) -> Tuple[bool, dict]:
        try:
            computed_sig = hmac.new(self.__secret_key, raw_packet.encode(), hashlib.sha256).hexdigest()
            if not hmac.compare_digest(computed_sig, signature):
                return False, {"error": "SECURITY_ALERT: Signature verification failed."}
            
            payload = json.loads(raw_packet)
            if payload.get("action") == "SET_PUMP_PRESSURE":
                val = float(payload.get("value", 0.0))
                if not (self.SAFE_PRESSURE_MIN <= val <= self.SAFE_PRESSURE_MAX):
                    return False, {"error": f"GUARDRAIL_VIOLATION: Pressure {val} mmHg out of safe limits."}
            
            return True, payload
        except Exception as e:
            return False, {"error": f"PACKET_EXCEPTION: {str(e)}"}
