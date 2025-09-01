#include <stdio.h>
#define M_PI 3.14159265358979323846

int main() {
    double radius, area;

    printf("Введите радиус круга: ");
    scanf("%lf", &radius);

    // Вычисляем площадь круга по формуле A = π * r^2
    area = M_PI * radius * radius;

    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);

    return 0;
}