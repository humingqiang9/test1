#include <stdio.h>
#include <math.h>

int main() {
    double radius, area;
    const double PI = 3.14159265359;
    
    printf("Введите радиус круга: ");
    scanf("%lf", &radius);
    
    area = PI * radius * radius;
    
    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);
    
    return 0;
}