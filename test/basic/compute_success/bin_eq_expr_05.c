int main() {
    int x[ 3 ];
    int y[ 3 ];

    int *x_00 = x + 0;
    int *x_03 = x + 3;

    int *y_00 = y + 0;
    int *y_03 = y + 3;

    assert( x_00  == x + 0 );
    assert( x + 0 == x_00  );
    assert( x_00  == x_00  );

    assert( x_03  == x + 3 );
    assert( x + 3 == x_03  );
    assert( x_03  == x_03  );

    assert( !( x_00  == x + 3 ) );
    assert( !( x + 3 == x_00  ) );

    assert( !( x_03  == x + 0 ) );
    assert( !( x + 0 == x_03  ) );

    assert( !( y + 0 == x_00  ) );
    assert( !( x_00  == y + 0 ) );

    assert( !( y_00 == x_00 ) );
    assert( !( x_00 == y_00 ) );

    assert( !( y + 3 == x_03  ) );
    assert( !( x_03  == y + 3 ) );

    assert( !( y_03 == x_03 ) );
    assert( !( x_03 == y_03 ) );

    assert( !( x_00 == nullptr ) );
    assert( !( nullptr == x_00 ) );

    assert( !( x_03 == nullptr ) );
    assert( !( nullptr == x_03 ) );

    return 0;
}
