int main() {
    auto x = "abc";

    assert( x[ 0 ] == 'a'  );
    assert( x[ 1 ] == 'b'  );
    assert( x[ 2 ] == 'c'  );
    assert( x[ 3 ] == '\0' );

    assert(
        _Generic( ( x ),
            typeof( char * ): 1,
            default: 0
        )
    );

    return 0;
}
