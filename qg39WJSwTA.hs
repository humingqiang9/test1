-- Factorial function in Haskell
-- This module provides a function to compute the factorial of a number

module Factorial where

-- Compute the factorial of a number using recursion
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Alternative implementation using pattern matching for better handling of negative numbers
factorialSafe :: Integer -> Maybe Integer
factorialSafe n
  | n < 0     = Nothing
  | n == 0    = Just 1
  | otherwise = Just (n * factorial (n - 1))

-- Example usage:
-- factorial 5     -- Returns 120
-- factorialSafe 5 -- Returns Just 120
-- factorialSafe (-5) -- Returns Nothing