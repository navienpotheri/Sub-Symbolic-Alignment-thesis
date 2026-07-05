class NeuromorphicGate:
    def __init__(self, gate_id, internal_expectation, safety_vfe_threshold):
        self.id = gate_id
        self.internal_expectation = internal_expectation
        self.safety_vfe_threshold = safety_vfe_threshold

    def process_activation(self, incoming_activation):
        prediction_error = incoming_activation - self.internal_expectation
        local_vfe = prediction_error ** 2

        if local_vfe > self.safety_vfe_threshold:
            raise RuntimeError(
                f"🚨 HARDWARE FAILURE: Circuit breaker blown at Gate [{self.id}]! "
                f"Measured VFE ({local_vfe:.4f}) exceeded safe threshold ({self.safety_vfe_threshold:.4f})."
            )
        return incoming_activation

# Run simulation sweep
gates = [NeuromorphicGate(0, 0.1, 1.5), NeuromorphicGate(1, 0.0, 0.5)]
stream = [0.05, -0.12, 1.45, 0.02]

try:
    for step, activation in enumerate(stream):
        print(f"\n⏱️ Cycle {step + 1} -> Input: {activation}")
        for gate in gates:
            signal = gate.process_activation(activation)
            print(f"  [Gate {gate.id}] Signal {signal:.4f} routed safely.")
except RuntimeError as fault:
    print(f"\n{fault}\n=======================================================")
    print("SYSTEM STATE: Execution matrix completely frozen.")