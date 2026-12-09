#include <stdlib.h>

int main() {
    int x;
    int *y = &x;

    free( y );

    return 0;
}
