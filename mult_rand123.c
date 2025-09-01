#include <stdio.h>

int main() {
    float num1, num2, producto;
    
    printf("Ingrese el primer número: ");
    scanf("%f", &num1);
    
    printf("Ingrese el segundo número: ");
    scanf("%f", &num2);
    
    producto = num1 * num2;
    
    printf("El producto de %.2f y %.2f es: %.2f\n", num1, num2, producto);
    
    return 0;
}