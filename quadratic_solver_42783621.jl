#!/usr/bin/env julia

"""
    solve_quadratic(a, b, c)

Solve the quadratic equation ax² + bx + c = 0.

Returns a tuple with the roots. 
- For two real roots, returns (root1, root2)
- For one real root, returns (root1,)
- For complex roots, returns (root1, root2) as complex numbers
"""
function solve_quadratic(a, b, c)
    # Check if it's actually a quadratic equation
    if a == 0
        if b == 0
            if c == 0
                return ("Infinite solutions",)
            else
                return ("No solution",)
        else
            # Linear equation: bx + c = 0
            root = -c / b
            return (root,)
        end
    end
    
    # Calculate discriminant
    discriminant = b^2 - 4*a*c
    
    if discriminant > 0
        # Two distinct real roots
        root1 = (-b + sqrt(discriminant)) / (2*a)
        root2 = (-b - sqrt(discriminant)) / (2*a)
        return (root1, root2)
    elseif discriminant == 0
        # One real root (repeated)
        root = -b / (2*a)
        return (root,)
    else
        # Two complex roots
        real_part = -b / (2*a)
        imaginary_part = sqrt(-discriminant) / (2*a)
        root1 = complex(real_part, imaginary_part)
        root2 = complex(real_part, -imaginary_part)
        return (root1, root2)
    end
end

# Example usage:
# println(solve_quadratic(1, -3, 2))  # Should give (2.0, 1.0)
# println(solve_quadratic(1, -2, 1))  # Should give (1.0,)
# println(solve_quadratic(1, 0, 1))   # Should give (0.0+1.0im, 0.0-1.0im)