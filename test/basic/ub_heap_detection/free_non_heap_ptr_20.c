#include <stdlib.h>

int foo( int x, int arr[ x ][ x ] ) {
    free( arr );

    return 0;
}

int main() {
    int arr[ 4 ][ 4 ];

    foo( 4, arr );

    return 0;
}
