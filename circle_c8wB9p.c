#include <stdio.h>
#include <math.h>

// Функция для вычисления площади круга
float calculate_area(float radius) {
    const float PI = 3.14159265359;
    return PI * radius * radius;
}

int main() {
    float radius;

    printf("Введите радиус круга: ");
    scanf("%f", &radius);

    // Вычисляем площадь круга
    float area = calculate_area(radius);

    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);

    return 0;
}