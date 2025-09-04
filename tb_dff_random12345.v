// Testbench for D Flip-Flop
// Filename: tb_dff_random12345.v

`timescale 1ns / 1ps

module tb_dff;

    // Declare inputs and outputs
    reg clk;
    reg rst;
    reg d;
    wire q;

    // Instantiate the DFF module
    dff uut (
        .clk(clk),
        .rst(rst),
        .d(d),
        .q(q)
    );

    // Clock generation
    always begin
        #5 clk = ~clk;  // 10ns period clock
    end

    // Test procedure
    initial begin
        // Initialize inputs
        clk = 0;
        rst = 1;
        d = 0;

        // Apply reset
        #10;
        rst = 0;
        
        // Test sequence
        #10 d = 1;
        #10 d = 0;
        #10 d = 1;
        #10 d = 1;
        #10 d = 0;
        
        // Finish simulation
        #20 $finish;
    end

    // Monitor outputs
    initial begin
        $monitor("Time = %0t: clk = %b, rst = %b, d = %b, q = %b", $time, clk, rst, d, q);
    end

endmodule