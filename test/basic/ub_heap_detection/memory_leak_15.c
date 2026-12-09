#include <assert.h>
#include <stdlib.h>

struct Tmp {
    char *x;
};

int main() {
    struct Tmp *ptr_1 = ( struct Tmp * ) malloc( sizeof( struct Tmp ) );
    assert( ptr_1 != nullptr );

    ptr_1->x = ( char * ) malloc( sizeof( char ) );
    assert( ptr_1->x != nullptr );

    free( ptr_1 );

    return 0;
}
