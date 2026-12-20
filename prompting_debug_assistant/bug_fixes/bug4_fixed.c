#include <stdio.h>

/**
 * factorial - computes n! (n factorial) with a loop
 * @n: a number from 0 to 12
 *
 * Return: n!, or 1 when n is 0
 */
int factorial(int n)
{
    int result = 1;
    int i;

    for (i = 2; i <= n; i++)
        result = result * i;

    return (result);
}

/**
 * main - prints 0! to 5!
 *
 * Return: Always 0
 */
int main(void)
{
    int n;

    for (n = 0; n <= 5; n++)
        printf("%d! = %d\n", n, factorial(n));
    return (0);
}
