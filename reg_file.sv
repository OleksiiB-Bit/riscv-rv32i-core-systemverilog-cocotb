module reg_file(
	input logic clk,
	input logic rst_n,
	input logic we3,
	input logic [4:0] ra1,
	input logic [4:0] ra2,
	input logic [4:0] wa3,
	input logic [31:0] wd3,
	output logic [31:0] rd1,
	output logic [31:0] rd2
);

logic [31:0] regs [31:0];

always_ff @(posedge clk or negedge rst_n) begin
	if (!rst_n) begin
		for (int i = 0; i <32; i++) begin
			regs[i] <= '0;
		end
	end else if (we3 && (wa3 != 5'd0)) begin
		regs[wa3] <= wd3;
	end
end

assign rd1 = (ra1 == 5'd0) ? '0 : regs[ra1];
assign rd2 = (ra2 == 5'd0) ? '0 : regs[ra2];

endmodule
