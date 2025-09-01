#include <stdio.h>

int main() {
    float radius, area;

    printf("Введите радиус круга: ");
    scanf("%f", &radius);

    // Используем приближенное значение числа Пи
    area = 3.14159 * radius * radius;

    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);

    return 0;
}