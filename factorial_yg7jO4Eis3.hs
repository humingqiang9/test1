-- Factorial function in Haskell
-- This module provides functions to compute the factorial of a number

module Factorial where

-- Recursive implementation of factorial
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Tail-recursive implementation of factorial
factorialTR :: Integer -> Integer
factorialTR n = facHelper n 1
  where
    facHelper 0 acc = acc
    facHelper x acc = facHelper (x - 1) (x * acc)

-- Using product function (more idiomatic Haskell)
factorialProd :: Integer -> Integer
factorialProd n = product [1..n]

-- Example usage:
-- factorial 5   -- Returns 120
-- factorialTR 5 -- Returns 120
-- factorialProd 5 -- Returns 120