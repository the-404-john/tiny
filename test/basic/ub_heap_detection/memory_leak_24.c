#include <assert.h>
#include <stdlib.h>

int main() {
    int **arr = ( int ** ) realloc( nullptr, 2 * sizeof( int * ) );
    assert( arr != nullptr );

    arr[ 0 ] = ( int * ) malloc( sizeof( int ) );
    assert( arr[ 0 ] != nullptr );

    free( arr );

    return 0;
}
