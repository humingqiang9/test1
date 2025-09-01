#include <stdio.h>

int main() {
    float radius, area;

    printf("Введите радиус круга: ");
    scanf("%f", &radius);

    // Используем формулу площади круга: A = π * r^2
    // Для простоты используем приближенное значение π = 3.14159
    area = 3.14159 * radius * radius;

    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);

    return 0;
}