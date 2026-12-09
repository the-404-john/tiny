#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) malloc( sizeof( int ) );
    assert( ptr != nullptr );

    ptr = ( int * ) calloc( 1, sizeof( int ) );
    assert( ptr != nullptr );

    free( ptr );

    return 0;
}
