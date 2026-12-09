int main() {
    union Tmp {
        int x;
        float y;
    };

    union Tmp arr[ 2 ] = {
        [ 0 ] = { .x = 0 },
        [ 1 ] = { .x = 1 }
    };

    assert( arr[ 0 ].x == 0 );
    assert( arr[ 1 ].x == 1 );

    return 0;
}
