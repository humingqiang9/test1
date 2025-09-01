#include <stdio.h>

int main() {
    double num1, num2, resultado;

    printf("Ingrese el primer numero: ");
    scanf("%lf", &num1);

    printf("Ingrese el segundo numero: ");
    scanf("%lf", &num2);

    resultado = num1 * num2;

    printf("El resultado de %.2lf * %.2lf es: %.2lf\n", num1, num2, resultado);

    return 0;
}