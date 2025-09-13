-- Factorial function in Haskell
-- Using recursion

factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Main function to demonstrate usage
main :: IO ()
main = do
  putStrLn "Factorial examples:"
  putStrLn $ "factorial 0 = " ++ show (factorial 0)
  putStrLn $ "factorial 1 = " ++ show (factorial 1)
  putStrLn $ "factorial 5 = " ++ show (factorial 5)
  putStrLn $ "factorial 10 = " ++ show (factorial 10)