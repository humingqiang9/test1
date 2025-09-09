// Testbench for D Flip-Flop Module
`timescale 1ns / 1ps

module dff_tb;

// Declare signals for the testbench
reg clk;
reg rst_n;
reg d;
wire q;

// Instantiate the DFF module
dff uut (
    .clk(clk),
    .rst_n(rst_n),
    .d(d),
    .q(q)
);

// Clock generation
always begin
    #5 clk = ~clk; // 10ns period clock
end

// Test procedure
initial begin
    // Initialize signals
    clk = 0;
    rst_n = 0;
    d = 0;
    
    // Monitor signals
    $monitor("Time = %0t: clk = %b, rst_n = %b, d = %b, q = %b", $time, clk, rst_n, d, q);
    
    // Apply reset
    #15 rst_n = 1; // Release reset after 15ns
    
    // Apply various data inputs
    #10 d = 1;
    #10 d = 0;
    #10 d = 1;
    #10 d = 0;
    
    // Finish simulation
    #20 $finish;
end

endmodule