#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) malloc( 2 * sizeof( int ) );
    assert( ptr != nullptr );

    bool z = ( ptr + 1 ) >= ( ptr + 2 );

    return 0;
}
