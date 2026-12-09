#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    return 0;
}
