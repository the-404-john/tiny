int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp arr[ 2 ] = {
        [ 0 ] = { .x = 0, .y = 1 },
        [ 1 ] = { .x = 2, .y = 3 }
    };

    assert( arr[ 0 ].x == 0 );
    assert( arr[ 0 ].y == 1 );

    assert( arr[ 1 ].x == 2 );
    assert( arr[ 1 ].y == 3 );

    return 0;
}
