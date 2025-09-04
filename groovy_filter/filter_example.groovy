// Define a list of numbers
def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Define a closure to filter even numbers
def filterEven = { it % 2 == 0 }

// Apply the filter
def evenNumbers = numbers.findAll(filterEven)

// Print the results
println "Original list: ${numbers}"
println "Filtered list (even numbers): ${evenNumbers}"

// Another example with strings
def words = ["apple", "banana", "cherry", "date", "elderberry"]
def filterLongWords = { it.length() > 5 }
def longWords = words.findAll(filterLongWords)

println "\nOriginal words: ${words}"
println "Filtered words (length > 5): ${longWords}"