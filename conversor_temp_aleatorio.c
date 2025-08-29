#include <stdio.h>

int main() {
    float celsius, fahrenheit;
    
    printf("=== Conversor de Temperatura ===\n");
    printf("Digite a temperatura em Celsius: ");
    scanf("%f", &celsius);
    
    // Fórmula de conversão: F = (C * 9/5) + 32
    fahrenheit = (celsius * 9.0 / 5.0) + 32.0;
    
    printf("%.2f°C é igual a %.2f°F\n", celsius, fahrenheit);
    
    return 0;
}