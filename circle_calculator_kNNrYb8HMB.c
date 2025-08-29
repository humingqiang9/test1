#include <stdio.h>
#include <math.h>

int main() {
    float radius, area;

    printf("Введите радиус круга: ");
    scanf("%f", &radius);

    // Вычисляем площадь круга по формуле A = π * r^2
    area = M_PI * radius * radius;

    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);

    return 0;
}