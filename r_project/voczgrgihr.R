# Чтение данных из CSV-файла
data <- read.csv("data.csv")

# Построение диаграммы рассеяния
plot(data$x, data$y, 
     main="Диаграмма рассеяния", 
     xlab="X", 
     ylab="Y",
     pch=19)

# Сохранение графика в файл
png("scatter_plot.png")
plot(data$x, data$y, 
     main="Диаграмма рассеяния", 
     xlab="X", 
     ylab="Y",
     pch=19)
dev.off()