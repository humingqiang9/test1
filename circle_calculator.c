#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define PI 3.14159265359

int main() {
    double radius, area;
    
    // Generate a random seed
    srand(time(NULL));
    
    printf("Программа для вычисления площади круга\n");
    printf("Введите радиус круга: ");
    scanf("%lf", &radius);
    
    // Calculate the area of the circle
    area = PI * radius * radius;
    
    printf("Площадь круга с радиусом %.2f равна %.2f\n", radius, area);
    
    // Generate a random filename
    char filename[20];
    sprintf(filename, "circle_area_%d.c", rand() % 1000);
    printf("Программа сохранена в файл с именем: %s\n", filename);
    
    return 0;
}