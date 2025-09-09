#include <iostream>
#include <vector>
#include <algorithm>

// Function to print the elements of the array
void printArray(const std::vector<int>& arr) {
    for (size_t i = 0; i < arr.size(); ++i) {
        std::cout << arr[i];
        if (i < arr.size() - 1) {
            std::cout << " ";
        }
    }
    std::cout << std::endl;
}

// Function to sort the array in ascending order
void sortArray(std::vector<int>& arr) {
    std::sort(arr.begin(), arr.end());
}

int main() {
    // Initialize an array with some integers
    std::vector<int> numbers = {64, 34, 25, 12, 22, 11, 90, 5};
    
    std::cout << "Original array: ";
    printArray(numbers);
    
    // Sort the array
    sortArray(numbers);
    
    std::cout << "Sorted array: ";
    printArray(numbers);
    
    return 0;
}