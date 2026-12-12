SIM ?= icarus
TOPLEVEL_LANG ?= verilog
COMPILE_ARGS += -g2012

VERILOG_SOURCES += $(PWD)/riscv_core.sv $(PWD)/control_unit.sv $(PWD)/reg_file.sv $(PWD)/imm_gen.sv $(PWD)/alu.sv
TOPLEVEL = riscv_core
COCOTB_TEST_MODULES = test_riscv_core

include $(shell cocotb-config --makefiles)/Makefile.sim
