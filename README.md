# 32-Bit Single-Cycle RISC-V (RV32I) Processor Core

A modular 32-bit RISC-V (RV32I Base Integer Instruction Set) single-cycle processor core implemented from scratch in **SystemVerilog (IEEE 1800-2012)** and verified via end-to-end machine code execution in **Cocotb (Python)** with **Icarus Verilog**.

## Microarchitecture & Modules

* **`riscv_core.sv`**: Top-level single-cycle datapath integrating Program Counter (`PC`), instruction/data memory interfaces, and writeback multiplexers.
* **`control_unit.sv`**: Main and ALU instruction decoder supporting R-Type, I-Type, Load/Store (`LW`/`SW`), Branch (`BEQ`/`BNE`), Jump (`JAL`), and `LUI` instructions.
* **`alu.sv`**: 32-bit Arithmetic Logic Unit implementing 10 RV32I operations (`ADD`, `SUB`, `AND`, `OR`, `XOR`, `SLL`, `SRL`, `SRA`, `SLT`, `SLTU`) with zero-flag generation.
* **`reg_file.sv`**: 32×32-bit register file featuring dual asynchronous read ports, synchronous writeback, and hardwired-zero `x0`.
* **`imm_gen.sv`**: Combinatorial sign-extension immediate generator across all RV32I formats (`I`, `S`, `B`, `U`, `J`).

## Datapath Overview

```
+--------+     +---------------+     +---------------+     +-----------+     +--------------+
|   PC   |---->|  Instruction  |---->| Register File |---->|    ALU    |---->| Data Memory  |
| (32b)  |     |    Memory     |     |   (32 x 32)   |     |   (32b)   |     |    (RAM)     |
+--------+     +---------------+     +---------------+     +-----------+     +--------------+
    ^                  |                     ^                   |                   |
    |                  v                     |                   +---------+---------+
    |          +---------------+             |                             |
    +----------| Control Unit  |-------------+-----------------------------+
               |  & Imm Gen    |             (Writeback: rd)
               +---------------+
```
## Verification Suite (test_riscv_core.py)
Verified with automated Cocotb testbenches at both unit level (test_alu.py, test_reg_file.py, test_imm_gen.py, test_control_unit.py) and full-core level (test_riscv_core.py), executing an RV32I machine-code summation loop with conditional branching (BNE) and memory transfers (SW/LW).

## Quick Start & Execution
### Prerequisites
* Linux / WSL2
* Icarus Verilog (iverilog >= 12.0)
* Python 3.10+ with cocotb

### Run Test Suite
make clean && make
