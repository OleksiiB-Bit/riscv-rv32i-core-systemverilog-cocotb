import cocotb
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, RisingEdge


@cocotb.test()
async def test_riscv_program_execution(dut):
	"""Executes an RV32I machine code program (loop, ALU, branch, SW, LW)."""
	cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

	# RV32I Machine Code Program:
	# 0x00: ADDI x1, x0, 5      -> x1 = 5 (counter)
	# 0x04: ADDI x2, x0, 0      -> x2 = 0 (accumulator)
	# 0x08: ADD  x2, x2, x1     -> loop: x2 = x2 + x1
	# 0x0C: ADDI x1, x1, -1     -> x1 = x1 - 1
	# 0x10: BNE  x1, x0, -8     -> if x1 != 0 jump back to 0x08
	# 0x14: SW   x2, 0(x0)      -> RAM[0] = 15 (5+4+3+2+1)
	# 0x18: LW   x3, 0(x0)      -> x3 = RAM[0] = 15
	# 0x1C: JAL  x0, 0          -> halt loop
	imem = {
		0x00: 0x00500093,
		0x04: 0x00000113,
		0x08: 0x00110133,
		0x0C: 0xFFF08093,
		0x10: 0xFE009CE3,
		0x14: 0x00202023,
		0x18: 0x00002183,
		0x1C: 0x0000006F,
	}
	dmem = {}

	dut.rst_n.value = 0
	dut.imem_rdata.value = 0x00000013  # NOP (ADDI x0, x0, 0)
	dut.dmem_rdata.value = 0
	await RisingEdge(dut.clk)
	dut.rst_n.value = 1

	# Run 25 clock cycles and serve Instruction/Data Memory
	for _ in range(25):
		await FallingEdge(dut.clk)
		pc = int(dut.imem_addr.value)
		dut.imem_rdata.value = imem.get(pc, 0x00000013)

		addr = int(dut.dmem_addr.value)
		dut.dmem_rdata.value = dmem.get(addr, 0)

		await RisingEdge(dut.clk)
		if int(dut.dmem_we.value) == 1:
			dmem[addr] = int(dut.dmem_wdata.value)

	assert dmem.get(0) == 15, f"Expected RAM[0] == 15, got {dmem.get(0)}"
	assert int(dut.u_reg_file.regs[3].value) == 15, "Expected x3 == 15 after LW"
