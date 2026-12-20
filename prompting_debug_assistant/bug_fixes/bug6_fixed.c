#include <stdio.h>

/**
 * average - computes the average of an array of scores
 * @scores: the array of scores
 * @count: the number of scores in the array
 *
 * Return: the average of the scores, or 0.0 if count is 0 or less
 */
double average(int scores[], int count)
{
    int sum = 0;
    int i;

    if (count <= 0)
        return (0.0);

    for (i = 0; i < count; i++)
        sum += scores[i];

    return ((double)sum / count);
}

/**
 * main - prints the class average
 *
 * Return: Always 0
 */
int main(void)
{
    int scores[] = {10, 20, 30, 40, 50};
    int count = sizeof(scores) / sizeof(scores[0]);
    int pair[] = {7, 8};

    printf("Average: %.1f\n", average(scores, count));
    printf("Average: %.1f\n", average(pair, 2));
    printf("Average: %.1f\n", average(scores, 0));
    return (0);
}
