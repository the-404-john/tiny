#include <assert.h>
#include <stdlib.h>

int foo() {
    int *arr[ 2 ];

    arr[ 0 ] = ( int * ) calloc( 1, sizeof( int ) );
    assert( arr[ 0 ] != nullptr );

    return 3;
}

int main() {
    foo();

    return 0;
}
