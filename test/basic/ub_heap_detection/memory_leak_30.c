#include <assert.h>
#include <stdlib.h>

static int *arr[ 2 ];

int foo() {
    arr[ 0 ] = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( arr[ 0 ] != nullptr );

    return 3;
}

int main() {
    foo();

    return 0;
}
