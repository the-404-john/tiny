#include <stdlib.h>

int foo( int x, float y ) {
    return 3;
}

int main() {
    free( foo );

    return 0;
}
