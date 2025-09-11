# Generate random data
set.seed(123)  # For reproducibility
x <- rnorm(100, mean = 50, sd = 10)
y <- 2 * x + rnorm(100, mean = 0, sd = 5)

# Generate a random filename
random_name <- paste0("scatter_", format(Sys.time(), "%Y%m%d_%H%M%S"), "_", sample(1000:9999, 1), ".png")

# Create and save the scatter plot
png(file = random_name)
plot(x, y, 
     main = "Scatter Plot of Random Data",
     xlab = "X Values",
     ylab = "Y Values",
     pch = 19,
     col = "blue")
dev.off()

# Print the filename to console
cat("Scatter plot saved to:", random_name, "\n")