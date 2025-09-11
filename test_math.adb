-- Test program for Math_Operations package
-- File: test_math.adb

with Ada.Text_IO; use Ada.Text_IO;
with Math_Operations; use Math_Operations;

procedure Test_Math is
begin
   Put_Line("Testing Math_Operations package:");
   
   -- Test Factorial
   Put_Line("Factorial of 5 is: " & Natural'Image(Factorial(5)));
   
   -- Test GCD
   Put_Line("GCD of 12 and 18 is: " & Natural'Image(GCD(12, 18)));
   
   -- Test LCM
   Put_Line("LCM of 12 and 18 is: " & Natural'Image(LCM(12, 18)));
   
   -- Test Is_Prime
   if Is_Prime(17) then
      Put_Line("17 is a prime number");
   else
      Put_Line("17 is not a prime number");
   end if;
   
   -- Test Power
   Put_Line("2 raised to the power of 10 is: " & Integer'Image(Power(2, 10)));
   
end Test_Math;