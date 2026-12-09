#include <stdlib.h>

int foo( int arr[ 4 ][ 4 ] ) {
    free( arr );

    return 0;
}

int main() {
    int arr[ 4 ][ 4 ];

    foo( arr );

    return 0;
}
