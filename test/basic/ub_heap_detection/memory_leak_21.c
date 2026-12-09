#include <assert.h>
#include <stdlib.h>

struct Tmp {
    char *x;
};

void clean( struct Tmp *x ) {
    assert( x != nullptr );

    x->x = nullptr;
    free( x );
}

int main() {
    struct Tmp *x = ( struct Tmp * ) realloc( nullptr, sizeof( struct Tmp ) );
    assert( x != nullptr );

    x->x = malloc( sizeof( struct Tmp ) );
    assert( x->x != nullptr );

    clean( x );

    return 0;
}
