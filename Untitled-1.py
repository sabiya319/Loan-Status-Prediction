#include<stdio.h>
int main()
{
    int num;
    int *ptr;
    ptr=&num;
    printf("Enter an integer");
    scanf("%d",&num);
    if(*ptr%2==0)
    printf("nuber is even");
    else
    printf("number is odd");
    return 0;
}