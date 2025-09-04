-- Factorial implementation in Haskell
-- File generated with random name

-- Recursive implementation of factorial
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Alternative implementation using product
factorial' :: Integer -> Integer
factorial' n = product [1..n]

-- Guard implementation for better handling of negative numbers
factorialSafe :: Integer -> Maybe Integer
factorialSafe n
  | n < 0     = Nothing
  | n == 0    = Just 1
  | otherwise = Just (n * factorial (n - 1))

-- Example usage:
-- factorial 5     -- Returns 120
-- factorial' 5    -- Returns 120
-- factorialSafe 5 -- Returns Just 120
-- factorialSafe (-5) -- Returns Nothing