#include <assert.h>
#include <stdlib.h>

int* foo() {
    return realloc( nullptr, sizeof( int ) );
}

int main() {
    int *x = foo();
    assert( x != nullptr );

    return 0;
}
