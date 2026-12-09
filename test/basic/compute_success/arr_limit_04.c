struct Tmp {
    int x;
    int y;
};

struct Tmp arr[ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ]
              [ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ];

int main() {
    struct Tmp x = { .x = 0, .y = 1 };

    arr[ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ]
       [ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ] = x;

    assert( arr[ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ]
               [ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ].x == x.x );

    assert( arr[ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ]
               [ 0 ][ 0 ][ 0 ] [ 0 ][ 0 ][ 0 ].y == x.y );

    return 0;
}
