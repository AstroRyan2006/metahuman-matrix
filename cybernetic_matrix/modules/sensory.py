import random
import threading

class MetahumanSensoryArray:
    """
    Acts as the bidirectional Brain-Computer Interface (BCI).
    Translates raw environmental data into biological action potentials.
    """
    def __init__(self):
        self.lock = threading.Lock()
        self.raw_environmental_data_mbps = 0.0
        self.compressed_neural_insights = 0.0
        self.bci_overload_warning = False
        
        # The absolute maximum data packets the biological brain can process per second
        # without inducing an epileptic seizure.
        self.BIOLOGICAL_CORTEX_MAX_LIMIT = 20.0 

    def scan_environment(self):
        """Simulates the chassis absorbing raw network, thermal, and LIDAR data."""
        with self.lock:
            # Generating massive spikes of raw data (e.g., walking into a server farm)
            self.raw_environmental_data_mbps = random.uniform(500.0, 8500.0)

    def process_cognitive_offload(self) -> float:
        """
        The Digital Brain compresses the terabytes of data down into
        pure, actionable instinct before passing it to the biology.
        """
        with self.lock:
            # Digital compression ratio (turning raw noise into structured insight)
            compression_ratio = 0.002
            safe_influx = self.raw_environmental_data_mbps * compression_ratio
            
            # The Firewall protecting the visual cortex from data seizures
            if safe_influx > self.BIOLOGICAL_CORTEX_MAX_LIMIT:
                self.bci_overload_warning = True
                self.compressed_neural_insights = self.BIOLOGICAL_CORTEX_MAX_LIMIT # Hard throttle
            else:
                self.bci_overload_warning = False
                self.compressed_neural_insights = safe_influx
                
            return self.compressed_neural_insights
