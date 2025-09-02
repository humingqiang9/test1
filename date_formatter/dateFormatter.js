/**
 * Formats a date in DD/MM/AAAA format and saves it to a file with a random name
 * @param {Date} date - The date to format (defaults to current date if not provided)
 * @returns {string} The file name where the date was saved
 */
function formatDateAndSave(date = new Date()) {
    // Format the date in DD/MM/AAAA format
    const day = String(date.getDate()).padStart(2, '0');
    const month = String(date.getMonth() + 1).padStart(2, '0'); // Months are 0-indexed
    const year = date.getFullYear();
    const formattedDate = `${day}/${month}/${year}`;
    
    // Generate a random file name
    const randomName = Math.random().toString(36).substring(2, 10);
    const fileName = `${randomName}.txt`;
    
    // Save the formatted date to the file
    try {
        require('fs').writeFileSync(fileName, formattedDate, 'utf8');
        console.log(`Date "${formattedDate}" saved to file: ${fileName}`);
        return fileName;
    } catch (error) {
        console.error('Error saving date to file:', error);
        return null;
    }
}

// Example usage:
// const fileName = formatDateAndSave(); // Uses current date
// const fileName = formatDateAndSave(new Date(2023, 11, 25)); // Uses specific date

module.exports = formatDateAndSave;