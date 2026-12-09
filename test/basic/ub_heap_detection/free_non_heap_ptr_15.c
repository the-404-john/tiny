#include <stdlib.h>

int foo( int x, int arr[ x ] ) {
    free( arr );

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( 1, arr );

    return 0;
}
