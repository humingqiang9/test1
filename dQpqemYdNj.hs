-- Factorial.hs
-- A simple Haskell program to compute factorial

factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Alternative implementation using product
factorial' :: Integer -> Integer
factorial' n = product [1..n]

-- Example usage:
-- factorial 5  -- Returns 120
-- factorial' 5 -- Also returns 120