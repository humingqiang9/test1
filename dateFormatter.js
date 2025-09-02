// Function to format date in DD/MM/AAAA format
function formatDateToDDMMYYYY(date) {
    const day = String(date.getDate()).padStart(2, '0');
    const month = String(date.getMonth() + 1).padStart(2, '0'); // Months are zero-indexed
    const year = date.getFullYear();
    return `${day}/${month}/${year}`;
}

// Function to generate a random filename
function generateRandomFilename() {
    const characters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
    let result = '';
    for (let i = 0; i < 10; i++) {
        result += characters.charAt(Math.floor(Math.random() * characters.length));
    }
    return result + '.txt';
}

// Function to save formatted date to a file with random name
function saveFormattedDate() {
    const now = new Date();
    const formattedDate = formatDateToDDMMYYYY(now);
    const filename = generateRandomFilename();
    
    // Create a Blob with the formatted date
    const blob = new Blob([formattedDate], { type: 'text/plain' });
    
    // Create a link element to trigger the download
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = filename;
    
    // Trigger the download
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Export functions for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { formatDateToDDMMYYYY, generateRandomFilename, saveFormattedDate };
}