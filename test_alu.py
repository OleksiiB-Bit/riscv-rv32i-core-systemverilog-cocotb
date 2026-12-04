import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_alu_operations(dut):
	"""Verifies all 10 RV32I ALU operations and the zero status flag."""

	# 1. ADD (15 + 27 = 42)
	dut.a.value = 15
	dut.b.value = 27
	dut.alu_ctrl.value = 0b0000
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 42 and int(dut.zero.value) == 0

	# 2. SUB & zero flag (50 - 50 = 0 -> zero = 1)
	dut.a.value = 50
	dut.b.value = 50
	dut.alu_ctrl.value = 0b0001
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0 and int(dut.zero.value) == 1

	# 3. AND, OR, XOR
	dut.a.value = 0xFF00FF00
	dut.b.value = 0x0F0F0F0F
	dut.alu_ctrl.value = 0b0010  # AND
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0x0F000F00

	dut.alu_ctrl.value = 0b0011  # OR
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0xFF0FFF0F

	dut.alu_ctrl.value = 0b0100  # XOR
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0xF00FF00F

	# 4. SLL, SRL, SRA (arithmetic shift right preserves sign bit)
	dut.a.value = 0x80000000  # -2147483648 in two's complement
	dut.b.value = 4
	dut.alu_ctrl.value = 0b0101  # SLL
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0

	dut.alu_ctrl.value = 0b0110  # SRL (logical: fills with 0s)
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0x08000000

	dut.alu_ctrl.value = 0b0111  # SRA (arithmetic: fills with 1s)
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0xF8000000

	# 5. SLT (signed: -5 < 3 -> 1) vs SLTU (unsigned: 0xFFFFFFFB > 3 -> 0)
	dut.a.value = 0xFFFFFFFB  # -5 signed
	dut.b.value = 3
	dut.alu_ctrl.value = 0b1000  # SLT
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 1

	dut.alu_ctrl.value = 0b1001  # SLTU
	await Timer(1, unit="ns")
	assert int(dut.result.value) == 0
