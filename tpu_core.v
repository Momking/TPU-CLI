module tpu_core (
    input  logic clk,
    input  logic rst,
    input  logic start,
    input  logic [15:0] a [0:3][0:3],
    input  logic [15:0] b [0:3][0:3],
    output logic done,
    output logic [31:0] c [0:3][0:3]
);

    integer i, j, k;
    logic [31:0] sum;

    always_ff @(posedge clk or posedge rst) begin
        if (rst) begin
            done <= 0;
            for (i=0; i<4; i++) 
                for (j=0; j<4; j++) 
                    c[i][j] <= 0;
        end else if (start) begin
            for (i=0; i<4; i++) begin
                for (j=0; j<4; j++) begin
                    sum = 0; // blocking assignment = fine for local variable
                    for (k=0; k<4; k++) begin
                        /* verilator lint_off BLKSEQ */
			sum = sum + a[i][k] * b[k][j];
			/* verilator lint_on BLKSEQ */
                    end
                    c[i][j] <= sum; // register output
                end
            end
            done <= 1;
        end
    end
endmodule

