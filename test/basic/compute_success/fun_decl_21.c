struct Tmp {
    int x;
    int y;
};

int foo( struct Tmp arr[] ) {
    assert( arr[ 0 ].x != 0 );
    assert( arr[ 0 ].y != 0 );

    arr[ 0 ].x = 0;
    arr[ 0 ].y = 0;

    assert( arr[ 0 ].x == 0 );
    assert( arr[ 0 ].y == 0 );

    return 3;
}

int main() {
    struct Tmp arr_01[ 1 ] = {
        { .x = 1, .y = 2 }
    };

    assert( arr_01[ 0 ].x == 1 );
    assert( arr_01[ 0 ].y == 2 );

    assert( 3 == foo( arr_01 ) );

    assert( arr_01[ 0 ].x == 0 );
    assert( arr_01[ 0 ].y == 0 );

    struct Tmp arr_02[ 2 ] = {
        { .x = 1, .y = 2 },
        { .x = 3, .y = 4 }
    };

    assert( arr_02[ 0 ].x == 1 );
    assert( arr_02[ 0 ].y == 2 );

    assert( arr_02[ 1 ].x == 3 );
    assert( arr_02[ 1 ].y == 4 );

    assert( 3 == foo( arr_02 ) );

    assert( arr_02[ 0 ].x == 0 );
    assert( arr_02[ 0 ].y == 0 );

    assert( arr_02[ 1 ].x == 3 );
    assert( arr_02[ 1 ].y == 4 );

    return 0;
}
