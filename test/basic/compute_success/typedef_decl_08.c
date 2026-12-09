typedef struct {
    int x;
    int y;
} X;

int main() {
    X x = { .x = 0, .y = 1 };

    assert(
        _Generic( x,
            X: 1,
            default: 0
        )
    );

    assert(
        _Generic( ( typeof( x ) ){},
            X: 1,
            default: 0
        )
    );

    assert( sizeof( x ) == sizeof( X ) );
    static_assert( sizeof( x ) == sizeof( X ) );

    assert( sizeof( typeof( x ) ) == sizeof( X ) );
    static_assert( sizeof( typeof( x ) ) == sizeof( X ) );

    return 0;
}
