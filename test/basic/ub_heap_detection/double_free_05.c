#include <assert.h>
#include <stdlib.h>

int foo( int *x ) {
    free( x );

    return 3;
}

int main() {
    int *ptr = ( int * ) calloc( 1, sizeof( int ) );
    assert( ptr != nullptr );

    foo( ptr );
    free( ptr );

    return 0;
}
