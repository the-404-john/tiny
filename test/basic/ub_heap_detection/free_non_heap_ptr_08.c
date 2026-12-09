#include <stdlib.h>

int main() {
    static int x = 0;
    int *y = &x;

    free( y );

    return 0;
}
