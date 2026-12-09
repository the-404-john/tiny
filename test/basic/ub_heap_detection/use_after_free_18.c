#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) realloc( nullptr, 2 * sizeof( int ) );
    assert( ptr != nullptr );

    bool z = ( ptr + 1 ) <= ( ptr + 2 );

    return 0;
}
