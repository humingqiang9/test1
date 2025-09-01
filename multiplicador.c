#include <stdio.h>

int main() {
    double num1, num2, producto;

    printf("Ingrese el primer número: ");
    scanf("%lf", &num1);

    printf("Ingrese el segundo número: ");
    scanf("%lf", &num2);

    producto = num1 * num2;

    printf("El producto de %.2lf y %.2lf es: %.2lf\n", num1, num2, producto);

    return 0;
}