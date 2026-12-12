import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_control_unit_decode(dut):
	"""Verifies RV32I main & ALU control signals across instruction types."""

	# 1. R-Type SUB (opcode=0110011, funct3=000, funct7_5=1)
	dut.opcode.value = 0b0110011
	dut.funct3.value = 0b000
	dut.funct7_5.value = 1
	dut.zero.value = 0
	await Timer(1, unit="ns")
	assert int(dut.reg_write.value) == 1 and int(dut.alu_src.value) == 0
	assert int(dut.alu_ctrl.value) == 0b0001  # SUB

	# 2. LW (opcode=0000011, funct3=010 -> must still select ADD=0000, not SLT!)
	dut.opcode.value = 0b0000011
	dut.funct3.value = 0b010
	dut.funct7_5.value = 0
	await Timer(1, unit="ns")
	assert int(dut.reg_write.value) == 1 and int(dut.alu_src.value) == 1
	assert int(dut.result_src.value) == 0b01 and int(dut.alu_ctrl.value) == 0b0000

	# 3. SW (opcode=0100011, funct3=010)
	dut.opcode.value = 0b0100011
	await Timer(1, unit="ns")
	assert int(dut.mem_write.value) == 1 and int(dut.reg_write.value) == 0
	assert int(dut.alu_ctrl.value) == 0b0000

	# 4. BEQ taken (opcode=1100011, funct3=000, zero=1 -> pc_src=1)
	dut.opcode.value = 0b1100011
	dut.funct3.value = 0b000
	dut.zero.value = 1
	await Timer(1, unit="ns")
	assert int(dut.pc_src.value) == 1 and int(dut.alu_ctrl.value) == 0b0001

	# 5. BNE not taken (opcode=1100011, funct3=001, zero=1 -> pc_src=0)
	dut.funct3.value = 0b001
	await Timer(1, unit="ns")
	assert int(dut.pc_src.value) == 0
