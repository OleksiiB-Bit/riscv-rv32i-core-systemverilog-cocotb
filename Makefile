SIM ?= icarus
TOPLEVEL_LANG ?= verilog
COMPILE_ARGS += -g2012

VERILOG_SOURCES += $(PWD)/reg_file.sv
TOPLEVEL = reg_file
COCOTB_TEST_MODULES = test_reg_file

include $(shell cocotb-config --makefiles)/Makefile.sim
