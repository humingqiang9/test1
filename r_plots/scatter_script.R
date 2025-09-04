# Generate random data
set.seed(123)  # For reproducibility
n <- 100
x <- rnorm(n, mean = 50, sd = 10)
y <- 2 * x + rnorm(n, mean = 0, sd = 5)

# Create a random filename
random_name <- paste0("scatter_plot_", sample(100000:999999, 1), ".png")

# Open PNG device with the random filename
png(random_name, width = 800, height = 600)

# Create the scatter plot
plot(x, y, 
     main = "Диаграмма рассеяния (Scatter Plot)",
     xlab = "X переменная", 
     ylab = "Y переменная",
     pch = 19, 
     col = "blue")

# Add a trend line
abline(lm(y ~ x), col = "red", lwd = 2)

# Close the graphics device
dev.off()

# Print the filename to console
cat("График сохранен в файл:", random_name, "\n")