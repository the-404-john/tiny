#include <assert.h>
#include <stdlib.h>

int main() {
    for ( int i = 0; i < 4; ++i ) {
        int *ptr = ( int * ) realloc( nullptr, sizeof( int ) );
        assert( ptr != nullptr );
    }

    return 0;
}
