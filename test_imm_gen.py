import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_imm_gen_formats(dut):
	"""Verifies sign-extended immediate generation for I, S, B, U, and J formats."""

	# 1. I-Type: ADDI x1, x2, -15 (imm[11:0] = -15 = 0xFF1, opcode = 0b0010011)
	dut.instr.value = (0xFF1 << 20) | 0b0010011
	await Timer(1, unit="ns")
	assert int(dut.imm_ext.value) == 0xFFFFFFF1, "I-type negative sign extension failed"

	# 2. S-Type: SW x2, 44(x1) -> imm = 44 = 0b0000010_01100 (imm[11:5]=1, imm[4:0]=12)
	dut.instr.value = (1 << 25) | (12 << 7) | 0b0100011
	await Timer(1, unit="ns")
	assert int(dut.imm_ext.value) == 44, "S-type immediate failed"

	# 3. B-Type: BEQ x1, x2, -8 -> imm = -8 (0xFFFFFFF8: bit12=1, bit11=1, [10:5]=0x3F, [4:1]=0xC)
	dut.instr.value = (1 << 31) | (0x3F << 25) | (0xC << 8) | (1 << 7) | 0b1100011
	await Timer(1, unit="ns")
	assert int(dut.imm_ext.value) == 0xFFFFFFF8, "B-type negative branch offset failed"

	# 4. U-Type: LUI x1, 0x12345 -> imm = 0x12345000
	dut.instr.value = (0x12345 << 12) | 0b0110111
	await Timer(1, unit="ns")
	assert int(dut.imm_ext.value) == 0x12345000, "U-type upper immediate failed"

	# 5. J-Type: JAL x1, +16 -> imm = 16 (bit20=0, [19:12]=0, bit11=0, [10:1]=8)
	dut.instr.value = (8 << 21) | 0b1101111
	await Timer(1, unit="ns")
	assert int(dut.imm_ext.value) == 16, "J-type jump offset failed"
