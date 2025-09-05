#include <iostream>
#include <cassert>
#include "calculator.h"

int main() {
    Calculator calc;
    
    // Test addition
    assert(calc.add(2, 3) == 5);
    assert(calc.add(-1, 1) == 0);
    
    // Test multiplication
    assert(calc.multiply(3, 4) == 12);
    assert(calc.multiply(-2, 3) == -6);
    
    std::cout << "All tests passed!" << std::endl;
    return 0;
}