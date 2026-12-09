#include <stdlib.h>

int foo( int arr[ 1 ] ) {
    free( arr );

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( arr );

    return 0;
}
