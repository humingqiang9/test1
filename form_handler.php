<?php
// Check if the form was submitted
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Collect and sanitize input data
    $name = htmlspecialchars($_POST['name']);
    $email = htmlspecialchars($_POST['email']);
    $message = htmlspecialchars($_POST['message']);

    // Create a formatted string with the data
    $data = "Name: " . $name . "\n";
    $data .= "Email: " . $email . "\n";
    $data .= "Message: " . $message . "\n";
    $data .= "Submitted on: " . date("Y-m-d H:i:s") . "\n";
    $data .= str_repeat("-", 30) . "\n";

    // Generate a random filename
    $filename = uniqid('form_submission_', true) . '.txt';

    // Save the data to the file
    if (file_put_contents($filename, $data, FILE_APPEND | LOCK_EX)) {
        echo "Form submitted successfully. Data saved to $filename\n";
    } else {
        echo "Error saving data.\n";
    }
} else {
    echo "Invalid request method.\n";
}
?>