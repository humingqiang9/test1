-- Package specification for mathematical operations
-- File: Math_Operations.ads

package Math_Operations is

   -- Function to calculate the factorial of a number
   function Factorial (N : Natural) return Natural;

   -- Function to calculate the greatest common divisor (GCD)
   function GCD (A, B : Natural) return Natural;

   -- Function to calculate the least common multiple (LCM)
   function LCM (A, B : Natural) return Natural;

   -- Function to check if a number is prime
   function Is_Prime (N : Natural) return Boolean;

   -- Function to calculate power (Base raised to Exponent)
   function Power (Base : Integer; Exponent : Natural) return Integer;

end Math_Operations;