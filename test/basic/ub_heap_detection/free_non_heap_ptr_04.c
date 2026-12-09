#include <stdlib.h>

int main() {
    int arr[ 1 ];
    int *x = arr;

    free( x );

    return 0;
}
