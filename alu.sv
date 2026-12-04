module alu(
	input logic [31:0] a,
	input logic [31:0] b,
	input logic [3:0] alu_ctrl,
	output logic [31:0] result,
	output logic zero
);

always_comb begin
	case (alu_ctrl)
		4'b0000: begin
			result = a + b;		//ADD
		end
		4'b0001: begin
			result = a - b;		//SUB
		end
		4'b0010: begin
			result = a & b;		//AND
		end
		4'b0011: begin
			result = a | b;		//OR
		end
		4'b0100: begin
			result = a ^ b;		//XOR
		end
		4'b0101: begin
			result = a << b[4:0];	//SLL
		end
		4'b0110: begin
			result = a >> b[4:0];	//SRL
		end
		4'b0111: begin
			result = $signed(a) >>> b[4:0];		//SRA
		end
		4'b1000: begin
			result = ($signed(a) < $signed(b)) ? 32'd1 : 32'd0;	//SLT
		end
		4'b1001: begin
			result = (a < b) ? 32'd1 : 32'd0;	//SLTU
		end
		default: result = 32'd0;
	endcase
end

assign zero = (result == 32'd0);

endmodule
