#include <stdio.h>
#include <math.h>

int main() {
    double radius, area;
    const double PI = 3.14159265359;
    
    printf("Введите радиус круга: ");
    scanf("%lf", &radius);
    
    // Проверка на отрицательный радиус
    if (radius < 0) {
        printf("Ошибка: Радиус не может быть отрицательным.\n");
        return 1;
    }
    
    // Вычисление площади круга
    area = PI * radius * radius;
    
    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);
    
    return 0;
}