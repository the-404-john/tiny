#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    free( ptr );
    free( ptr );

    return 0;
}
