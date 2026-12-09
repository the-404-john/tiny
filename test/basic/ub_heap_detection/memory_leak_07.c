#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr = ( int * ) malloc( sizeof( int ) );
    assert( ptr != nullptr );

    ptr = ( int * ) malloc( sizeof( int ) );
    assert( ptr != nullptr );

    return 0;
}
