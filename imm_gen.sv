module imm_gen(
	input logic [31:0] instr,
	output logic [31:0] imm_ext
);

always_comb begin
	case (instr[6:0])
		7'b0010011, 7'b0000011, 7'b1100111: begin
			imm_ext = {{20{instr[31]}}, instr[31:20]};			// I-Type
		end
		7'b0100011: begin
			imm_ext = {{20{instr[31]}}, instr[31:25], instr[11:7]};		// S-Type
		end
		7'b1100011: begin
			imm_ext = {{19{instr[31]}}, instr[31], instr[7], instr[30:25], instr[11:8], 1'b0};	// B-Type
		end
		7'b0110111, 7'b0010111: begin
			imm_ext = {instr[31:12], 12'd0};				// U-Type
		end
		7'b1101111: begin
			imm_ext = {{11{instr[31]}}, instr[31], instr[19:12], instr[20], instr[30:21], 1'b0};	// J-Type
		end
		default: imm_ext = 32'd0;
	endcase
end
endmodule
