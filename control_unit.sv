module control_unit(
	input logic [6:0] opcode,
	input logic [2:0] funct3,
	input logic funct7_5,
	input logic zero,
	output logic pc_src,
	output logic [1:0] result_src,
	output logic mem_write,
	output logic alu_src,
	output logic reg_write,
	output logic [3:0] alu_ctrl
);

always_comb begin
	pc_src = 0;
	result_src = '0;
	mem_write = 0;
	alu_src = 0;
	reg_write = 0;
	alu_ctrl = '0;
	case (opcode)
		7'b0110011: begin		//R-Type
			reg_write = 1;
			alu_src = 0;
			mem_write = 0;
			result_src = 2'b00;
			case (funct3)
				3'b000: alu_ctrl = ((opcode == 7'b0110011) && funct7_5) ? 4'b0001 : 4'b0000;	// SUB : ADD/ADDI
				3'b111: alu_ctrl = 4'b0010;							// AND/ANDI
				3'b110: alu_ctrl = 4'b0011;							// OR/ORI
				3'b100: alu_ctrl = 4'b0100;							// XOR/XORI
				3'b001: alu_ctrl = 4'b0101;							// SLL/SLLI
				3'b101: alu_ctrl = (funct7_5) ? 4'b0111 : 4'b0110;				// SRA/SRAI : SRL/SRLI
				3'b010: alu_ctrl = 4'b1000;							// SLT/SLTI
				3'b011: alu_ctrl = 4'b1001;							// SLTU/SLTIU
				default: alu_ctrl = 4'b0000;
			endcase
		end
		7'b0010011: begin		//I-Type
			reg_write = 1;
			alu_src = 1;
			mem_write = 0;
			result_src = 2'b00;
		end
		7'b0000011: begin		//Load Word
			reg_write = 1;
			alu_src = 1;
			mem_write = 0;
			result_src = 2'b01;
			alu_ctrl = 4'b0000;
		end
		7'b0100011: begin		//Store Word
			reg_write = 0;
			alu_src = 1;
			mem_write = 1;
			result_src = 2'b00;
			alu_ctrl = 4'b0000;
		end
		7'b1100011: begin		//Branch(BEQ/BNE)
			reg_write = 0;
			alu_src = 0;
			mem_write = 0;
			result_src = 2'b00;
			alu_ctrl = 4'b0001;
			pc_src = (funct3 ==3'b000) ? zero : ~zero;
		end
		7'b1101111: begin		//Jump&Link
			reg_write = 1;
			alu_src = 0;
			mem_write = 0;
			result_src = 2'b10;
			pc_src = 1;
		end
		7'b0110111: begin		//Load Upper Imm
			reg_write = 1;
			alu_src = 1;
			mem_write = 0;
			result_src = 2'b00;
			alu_ctrl = 4'b0000;
		end
		default: begin
			pc_src = 0;
			result_src = 2'b00;
			mem_write = 0;
			alu_src = 0;
			reg_write = 0;
			alu_ctrl = 4'b0000;
		end
	endcase
end
endmodule
