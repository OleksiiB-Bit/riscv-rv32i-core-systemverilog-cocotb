module riscv_core(
	input logic clk,
	input logic rst_n,
	//Instruction Memory
	input logic [31:0] imem_rdata,
	output logic [31:0] imem_addr,
	//Data Memory
	input logic [31:0] dmem_rdata,
	output logic [31:0] dmem_addr,
	output logic [31:0] dmem_wdata,
	output logic dmem_we
);

//Wires to connect modules
logic alu_zero;
logic pc_src;
logic mem_write;
logic alu_src;
logic reg_write;
logic [1:0] result_src;
logic [3:0] alu_ctrl;
logic [31:0] imm_ext;
logic [31:0] alu_result;
logic [31:0] rd1;
logic [31:0] rd2;
logic [31:0] result;

//Program Counter
logic [31:0] pc, pc_next, pc_plus4, pc_target;
assign pc_plus4 = pc + 32'd4;
assign pc_target = pc + imm_ext;
assign pc_next = pc_src ? pc_target : pc_plus4;
assign imem_addr = pc;
always_ff @(posedge clk or negedge rst_n) begin
	pc <= (!rst_n) ? 32'd0 : pc_next;
end

//Connecting control_unit
control_unit u_control_unit(
	.opcode(imem_rdata[6:0]),
	.funct3(imem_rdata[14:12]),
	.funct7_5(imem_rdata[30]),
	.zero(alu_zero),
	.pc_src(pc_src),
	.result_src(result_src),
	.mem_write(mem_write),
	.alu_src(alu_src),
	.reg_write(reg_write),
	.alu_ctrl(alu_ctrl)
);

//Connecting reg_file
reg_file u_reg_file(
	.clk(clk),
	.rst_n(rst_n),
	.ra1(imem_rdata[19:15]),
	.ra2(imem_rdata[24:20]),
	.wa3(imem_rdata[11:7]),
	.we3(reg_write),
	.wd3(result),
	.rd1(rd1),
	.rd2(rd2)
);

//Connecting imm_gen
imm_gen u_imm_gen(
	.instr(imem_rdata),
	.imm_ext(imm_ext)
);

//Entry-Multiplexor alu
logic [31:0] src_b;
assign src_b = alu_src ? imm_ext : rd2;
alu u_alu(
	.a(src_a),
	.b(src_b),
	.alu_ctrl(alu_ctrl),
	.result(alu_result),
	.zero(alu_zero)
);

//Write-Multiplexor result_src
always_comb begin
	case (result_src)
		2'b00: result = alu_result;
		2'b01: result = dmem_rdata;
		2'b10: result = pc_plus4;
		default: result = alu_result;
	endcase
end
assign dmem_addr = alu_result;
assign dmem_wdata = rd2;
assign dmem_we = mem_write;

//Load Upper Immediate
logic [31:0] src_a;
assign src_a = (imem_rdata[6:0] == 7'b0110111) ? 32'd0 : rd1;

endmodule
