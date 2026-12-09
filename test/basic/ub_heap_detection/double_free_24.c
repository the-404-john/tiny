#include <assert.h>
#include <stdlib.h>

struct Tmp {
    char *ptr;
};

int foo( struct Tmp *x ) {
    free( x->ptr );

    return 3;
}

int main() {
    char *ptr = ( char * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    struct Tmp x = { .ptr = ptr };

    free( ptr );
    foo( &x );

    return 0;
}
