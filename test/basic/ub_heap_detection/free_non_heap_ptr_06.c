#include <stdlib.h>

int foo( int x, float y ) {
    return 3;
}

int main() {
    int ( *x )( int, float ) = foo;

    free( x );

    return 0;
}
