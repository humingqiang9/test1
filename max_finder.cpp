#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>

int main() {
    // Create a random number generator
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(1, 100);
    
    // Generate random array size between 5 and 15
    int size = dis(gen) % 11 + 5;
    
    // Create vector with random size
    std::vector<int> arr(size);
    
    // Fill array with random numbers
    std::cout << "Generated array: ";
    for (int i = 0; i < size; ++i) {
        arr[i] = dis(gen);
        std::cout << arr[i] << " ";
    }
    std::cout << std::endl;
    
    // Find maximum element using std::max_element
    int max_element = *std::max_element(arr.begin(), arr.end());
    
    // Alternative method: find maximum using loop
    int max_loop = arr[0];
    for (int i = 1; i < size; ++i) {
        if (arr[i] > max_loop) {
            max_loop = arr[i];
        }
    }
    
    // Output results
    std::cout << "Maximum element (using std::max_element): " << max_element << std::endl;
    std::cout << "Maximum element (using loop): " << max_loop << std::endl;
    
    return 0;
}