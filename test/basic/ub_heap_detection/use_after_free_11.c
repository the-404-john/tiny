#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) calloc( 1, sizeof( int ) );
    assert( ptr != nullptr );

    free( ptr );
    int *x = ptr;

    return 0;
}
