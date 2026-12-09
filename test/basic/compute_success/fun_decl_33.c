union Tmp {
    int x;
    float y;
};

int foo( union Tmp arr[ 2 ] ) {
    assert( arr[ 0 ].x != 0 );

    arr[ 0 ].x = 0;

    assert( arr[ 0 ].x == 0 );

    return 3;
}

int main() {
    union Tmp arr[ 2 ] = {
        { .x = 1 },
        { .x = 2 }
    };

    assert( arr[ 0 ].x == 1 );
    assert( arr[ 1 ].x == 2 );

    assert( 3 == foo( arr ) );

    assert( arr[ 0 ].x == 0 );
    assert( arr[ 1 ].x == 2 );

    return 0;
}

