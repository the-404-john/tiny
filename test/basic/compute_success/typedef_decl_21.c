typedef int X;

static_assert( sizeof( X ) == sizeof( int ) );

int main() {
    // God, I much I hate C.
    int x = 0;
    X *X = &x;

    assert(
        _Generic( X,
            int *: 1,
            default: 0
        )
    );

    assert(  X == &x );
    assert( *X == 0  );

    assert( sizeof( X ) == sizeof( int * ) );
    static_assert( sizeof( X ) == sizeof( int * ) );

    return 0;
}

static_assert( sizeof( X ) == sizeof( int ) );
