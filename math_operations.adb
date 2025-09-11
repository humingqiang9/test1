-- Package body for mathematical operations
-- File: Math_Operations.adb

package body Math_Operations is

   -- Function to calculate the factorial of a number
   function Factorial (N : Natural) return Natural is
   begin
      if N = 0 or N = 1 then
         return 1;
      else
         return N * Factorial(N - 1);
      end if;
   end Factorial;

   -- Function to calculate the greatest common divisor (GCD)
   function GCD (A, B : Natural) return Natural is
      Temp_A : Natural := A;
      Temp_B : Natural := B;
      Remainder : Natural;
   begin
      while Temp_B /= 0 loop
         Remainder := Temp_A mod Temp_B;
         Temp_A := Temp_B;
         Temp_B := Remainder;
      end loop;
      return Temp_A;
   end GCD;

   -- Function to calculate the least common multiple (LCM)
   function LCM (A, B : Natural) return Natural is
   begin
      if A = 0 or B = 0 then
         return 0;
      else
         return (A * B) / GCD(A, B);
      end if;
   end LCM;

   -- Function to check if a number is prime
   function Is_Prime (N : Natural) return Boolean is
   begin
      if N <= 1 then
         return False;
      elsif N <= 3 then
         return True;
      elsif N mod 2 = 0 or N mod 3 = 0 then
         return False;
      end if;

      declare
         I : Natural := 5;
      begin
         while I * I <= N loop
            if N mod I = 0 or N mod (I + 2) = 0 then
               return False;
            end if;
            I := I + 6;
         end loop;
         return True;
      end;
   end Is_Prime;

   -- Function to calculate power (Base raised to Exponent)
   function Power (Base : Integer; Exponent : Natural) return Integer is
      Result : Integer := 1;
      Temp_Base : Integer := Base;
      Temp_Exponent : Natural := Exponent;
   begin
      while Temp_Exponent > 0 loop
         if Temp_Exponent mod 2 = 1 then
            Result := Result * Temp_Base;
         end if;
         Temp_Exponent := Temp_Exponent / 2;
         Temp_Base := Temp_Base * Temp_Base;
      end loop;
      return Result;
   end Power;

end Math_Operations;