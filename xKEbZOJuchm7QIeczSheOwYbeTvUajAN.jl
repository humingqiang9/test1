"""
Solve a quadratic equation of the form ax^2 + bx + c = 0.

# Arguments
- `a::Float64`: Coefficient of x^2
- `b::Float64`: Coefficient of x
- `c::Float64`: Constant term

# Returns
- A tuple containing the solutions. If no real solutions exist, returns complex solutions.
"""
function solve_quadratic(a::Float64, b::Float64, c::Float64)
    # Calculate the discriminant
    discriminant = b^2 - 4*a*c

    if discriminant > 0
        # Two distinct real roots
        root1 = (-b + sqrt(discriminant)) / (2*a)
        root2 = (-b - sqrt(discriminant)) / (2*a)
        return (root1, root2)
    elseif discriminant == 0
        # One real root (repeated)
        root = -b / (2*a)
        return (root, root)
    else
        # Two complex conjugate roots
        real_part = -b / (2*a)
        imaginary_part = sqrt(-discriminant) / (2*a)
        root1 = Complex(real_part, imaginary_part)
        root2 = Complex(real_part, -imaginary_part)
        return (root1, root2)
    end
end