#include <assert.h>
#include <stdlib.h>

int main() {
    int *ptr_1 = ( int * ) calloc( 1, sizeof( int ) );
    assert( ptr_1 != nullptr );

    int *ptr_2 = ptr_1;

    free( ptr_2 );
    free( ptr_1 );

    return 0;
}
