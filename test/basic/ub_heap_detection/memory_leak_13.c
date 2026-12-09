#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) malloc( sizeof( int ) );
    assert( ptr != nullptr );

    ptr = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    free( ptr );

    return 0;
}
