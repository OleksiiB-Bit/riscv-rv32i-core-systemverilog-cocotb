import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


@cocotb.test()
async def test_reg_file_operations(dut):
	"""Verifies reset, synchronous write, dual asynchronous read, and hardwired x0."""
	cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

	# 1. Reset state check
	dut.rst_n.value = 0
	dut.we3.value = 0
	dut.ra1.value = 0
	dut.ra2.value = 0
	dut.wa3.value = 0
	dut.wd3.value = 0
	await RisingEdge(dut.clk)
	dut.rst_n.value = 1
	await RisingEdge(dut.clk)

	for reg_idx in range(32):
		dut.ra1.value = reg_idx
		await Timer(1, unit="ns")
		assert int(dut.rd1.value) == 0, f"Register x{reg_idx} not 0 after reset"

	# 2. Write to x5 and x10 with we3 = 1, read asynchronously on both ports
	dut.we3.value = 1
	dut.wa3.value = 5
	dut.wd3.value = 0x12345678
	await RisingEdge(dut.clk)

	dut.wa3.value = 10
	dut.wd3.value = 0xCAFEBABE
	await RisingEdge(dut.clk)
	dut.we3.value = 0

	dut.ra1.value = 5
	dut.ra2.value = 10
	await Timer(1, unit="ns")
	assert int(dut.rd1.value) == 0x12345678
	assert int(dut.rd2.value) == 0xCAFEBABE

	# 3. Attempt write with we3 = 0 (must be ignored)
	dut.wa3.value = 5
	dut.wd3.value = 0xFFFFFFFF
	await RisingEdge(dut.clk)
	await Timer(1, unit="ns")
	assert int(dut.rd1.value) == 0x12345678

	# 4. Attempt write to hardwired x0 with we3 = 1 (must remain 0)
	dut.we3.value = 1
	dut.wa3.value = 0
	dut.wd3.value = 0xDEADBEEF
	await RisingEdge(dut.clk)
	dut.we3.value = 0

	dut.ra1.value = 0
	await Timer(1, unit="ns")
	assert int(dut.rd1.value) == 0, "Register x0 must remain hardwired to 0"
