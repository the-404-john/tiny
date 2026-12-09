#include <stdlib.h>

int foo( int x[ 1 ] ) {
    free( x );

    return 3;
}

int main() {
    int x;

    foo( &x );

    return 0;
}
