#include <assert.h>
#include <stdlib.h>

int main() {
    for ( int i = 0; i < 4; ++i ) {
        int *ptr = ( int * ) calloc( 1, sizeof( int ) );
        assert( ptr != nullptr );
    }

    return 0;
}
