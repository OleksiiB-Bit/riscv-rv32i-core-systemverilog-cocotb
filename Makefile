SIM ?= icarus
TOPLEVEL_LANG ?= verilog
COMPILE_ARGS += -g2012

VERILOG_SOURCES += $(PWD)/imm_gen.sv
TOPLEVEL = imm_gen
COCOTB_TEST_MODULES = test_imm_gen

include $(shell cocotb-config --makefiles)/Makefile.sim
