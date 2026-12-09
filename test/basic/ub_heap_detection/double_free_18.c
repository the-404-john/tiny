#include <assert.h>
#include <stdlib.h>

struct Tmp {
    char *ptr;
};

int main() {
    char *ptr = ( char * ) realloc( nullptr, sizeof( int ) );
    assert( ptr != nullptr );

    struct Tmp x = { .ptr = ptr };

    free( x.ptr );
    free( ptr );

    return 0;
}
