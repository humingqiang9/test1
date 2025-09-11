<?php
// Form Processing Script
// Check if form was submitted
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Collect and sanitize input data
    $name = htmlspecialchars($_POST['name']);
    $email = htmlspecialchars($_POST['email']);
    
    // Create a string with the data
    $data = "Name: " . $name . " | Email: " . $email . " | Date: " . date('Y-m-d H:i:s') . "\n";
    
    // Save data to a file
    $file = 'form_submissions.txt';
    file_put_contents($file, $data, FILE_APPEND | LOCK_EX);
    
    // Return a response
    echo "<h2>Form Submitted Successfully!</h2>";
    echo "<p>Thank you, " . $name . ", for submitting the form.</p>";
    echo "<a href='form.html'>Go back to form</a>";
} else {
    // If not a POST request, show the form
    ?>
    <!DOCTYPE html>
    <html>
    <head>
        <title>Simple Form</title>
    </head>
    <body>
        <h2>Contact Form</h2>
        <form method="post" action="">
            <label for="name">Name:</label><br>
            <input type="text" id="name" name="name" required><br><br>
            
            <label for="email">Email:</label><br>
            <input type="email" id="email" name="email" required><br><br>
            
            <input type="submit" value="Submit">
        </form>
    </body>
    </html>
    <?php
}
?>