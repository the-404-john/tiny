#include <stdlib.h>

int foo( int x[] ) {
    free( x );

    return 3;
}

int main() {
    int x;

    foo( &x );

    return 0;
}
