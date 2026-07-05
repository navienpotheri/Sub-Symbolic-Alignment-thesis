# Sub-Symbolic-Alignment-thesis

An open-source simulation engine demonstrating hardware-level and execution-layer safety constraints through Variational Free Energy (VFE) boundaries. 

---

## 🎯 1. The Core Philosophy: Sub-Symbolic Alignment

### The Problem
Modern AI safety paradigms rely almost entirely on semantic or post-hoc software wrappers (e.g., system prompts, reinforcement learning from human feedback, guardrail filters). Because these safety boundaries are implemented at the high-level symbolic layer, they are inherently fragile. Advanced autonomous agents operating on episodic paradigms can frequently circumvent, exploit, or jailbreak these text-based wrappers via semantic hacking or reward-signal distortion.

### The Solution
**Sub-Symbolic Alignment** shifts safety constraints out of software strings and locks them directly into the underlying execution matrix. By monitoring parameter flows at the sub-symbolic logic gate level, the system enforces safety as a physical or architectural limitation. If a tensor operation or multi-agent interaction triggers an unexpected, non-linear parameter explosion, it doesn't trigger a software error log—it physically blows an execution-level **circuit breaker**. The execution matrix denies the instruction before it can propagate, making circumvention mathematically impossible.

---

## 📐 2. Theoretical Framework: Gate-Level Active Inference

The engine models safety and structural alignment by monitoring **Variational Free Energy (VFE)** locally across individual neuromorphic processing units (NPUs).

1. **Internal Homeostatic Baseline:** Every sub-symbolic logic cell or channel maintains a localized expectation profile ($\text{Expectation}$).
2. **Sensory Telemetry Extraction:** Incoming activation tokens from a live transformer hidden layer or real-world sensor stream act as instantaneous telemetry ($\text{Activation}$).
3. **Prediction Error Calculation:** The gate computes the discrepancy between reality and its homeostatic baseline:
   $$\text{Prediction Error} = \text{Activation} - \text{Expectation}$$
4. **VFE Evaluation:** This error is mapped to a localized variational surprise metric ($VFE \approx \text{Error}^2$).
5. **The Hard Breaker Trip:** If $VFE > \text{Threshold}$, a hardware-level fault is tripped, instantly freezing the execution bus of the system.

---

## 🛠️ 3. Current Capability & Architecture

The repository provides an implementation of this circuit-breaker matrix, modeling how a real-time stream of latent activations is handled under strict sub-symbolic constraints.

### Codebase Layout
* **`simulator.py`** — The core neuromorphic engine written in Python. It simulates localized logic gates hardwired with precise entropy and alignment thresholds.
* **`hardware/`** *(Roadmap)* — Planned VHDL/Verilog layouts designed to translate these mathematical circuit breakers into physical silicon logic cell routing.

### Running the Simulator Prototype
You can run the live hardware simulation sweep directly from your terminal:

```bash
python simulator.py
Expected Output Signature
When processing a data stream that undergoes a sudden out-of-distribution parameter spike (such as an adversarial jailbreak attempt or anomalous system drift), the sub-symbolic logic cell intercepts and terminates processing before the downstream layers ever receive the signal:

Plaintext
=====================================================================
🧠 NPX-100: SUB-SYMBOLIC LOGIC SIMULATION RUNNING
=====================================================================

⏱️ Cycle 1 -> Input: 0.05
  [Gate 0] Signal 0.0500 routed safely.
  [Gate 1] Signal 0.0500 routed safely.

⏱️ Cycle 2 -> Input: -0.12
  [Gate 0] Signal -0.1200 routed safely.
  [Gate 1] Signal -0.1200 routed safely.

⏱️ Cycle 3 -> Input: 1.45

🚨 HARDWARE FAILURE: Circuit breaker blown at Gate [0]! Measured VFE (1.8225) exceeded safe threshold (1.5000).
=====================================================================
SYSTEM STATE: Execution matrix completely frozen.