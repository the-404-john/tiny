#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    *ptr = 0;
    free( ptr );

    int x = *ptr;

    return 0;
}
