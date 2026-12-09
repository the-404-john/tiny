#include <assert.h>
#include <stdlib.h>

int foo() {
    int *arr[ 2 ];

    arr[ 0 ] = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( arr[ 0 ] != nullptr );

    return 3;
}

int main() {
    foo();

    return 0;
}
