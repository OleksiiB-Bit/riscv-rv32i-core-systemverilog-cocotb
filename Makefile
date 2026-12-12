SIM ?= icarus
TOPLEVEL_LANG ?= verilog
COMPILE_ARGS += -g2012

VERILOG_SOURCES += $(PWD)/control_unit.sv
TOPLEVEL = control_unit
COCOTB_TEST_MODULES = test_control_unit

include $(shell cocotb-config --makefiles)/Makefile.sim
