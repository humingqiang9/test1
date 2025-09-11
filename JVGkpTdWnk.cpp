#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>

int main() {
    // Initialize random seed
    std::srand(std::time(0));
    
    // Create an array with random numbers
    std::vector<int> numbers(10);
    std::cout << "Array elements: ";
    for (int i = 0; i < 10; ++i) {
        numbers[i] = std::rand() % 100 + 1; // Random numbers between 1 and 100
        std::cout << numbers[i] << " ";
    }
    std::cout << std::endl;
    
    // Find maximum element
    int maxElement = *std::max_element(numbers.begin(), numbers.end());
    
    // Output the result
    std::cout << "Maximum element in the array: " << maxElement << std::endl;
    
    return 0;
}