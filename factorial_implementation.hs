-- Factorial implementation in Haskell
-- This module provides a function to compute the factorial of a number

-- Recursive implementation of factorial
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Alternative implementation using product
factorial' :: Integer -> Integer
factorial' n = product [1..n]

-- Example usage:
-- factorial 5  -- Returns 120
-- factorial' 5 -- Also returns 120