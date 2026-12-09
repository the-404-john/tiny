#include <assert.h>
#include <stdlib.h>

int* foo() {
    return calloc( 1, sizeof( int ) );
}

int main() {
    int *x = foo();
    assert( x != nullptr );

    return 0;
}
