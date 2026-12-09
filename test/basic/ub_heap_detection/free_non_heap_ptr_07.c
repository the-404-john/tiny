#include <stdlib.h>

int main() {
    static int x = 0;

    free( &x );

    return 0;
}
