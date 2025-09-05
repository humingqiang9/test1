-- Student grades data
local student_grades = {
    ["Alice"] = { math = 95, science = 87, english = 92 },
    ["Bob"] = { math = 78, science = 85, english = 80 },
    ["Charlie"] = { math = 92, science = 90, english = 88 },
    ["Diana"] = { math = 88, science = 93, english = 91 }
}

-- Function to calculate the average grade for a student
local function calculate_average(grades)
    local sum = 0
    local count = 0
    for _, grade in pairs(grades) do
        sum = sum + grade
        count = count + 1
    end
    if count == 0 then
        return 0 -- Avoid division by zero
    end
    return sum / count
end

-- Calculate and print average for each student
print("Student Grade Averages:")
for student, grades in pairs(student_grades) do
    local average = calculate_average(grades)
    print(student .. ": " .. string.format("%.2f", average))
end

-- Find and print the class average
local total_class_average = 0
local num_students = 0
for student, grades in pairs(student_grades) do
    total_class_average = total_class_average + calculate_average(grades)
    num_students = num_students + 1
end

if num_students > 0 then
    local class_average = total_class_average / num_students
    print("\nClass Average: " .. string.format("%.2f", class_average))
else
    print("\nNo students found.")
end