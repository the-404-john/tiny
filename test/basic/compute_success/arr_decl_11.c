int main() {
    union Tmp {
        int x;
        float y;
    };

    union Tmp arr[ 2 ] = {
        [ 1 ] = { .x = 1 },
        [ 0 ] = { .x = 0 }
    };

    assert( arr[ 0 ].x == 0 );
    assert( arr[ 1 ].x == 1 );

    return 0;
}
