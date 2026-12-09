int main() {
    int x = 0;
    int * const x_01 = &x;
    int * const * const x_02 = &x_01;
    int * const * const * const x_03 = &x_02;
    int * const * const * const * const x_04 = &x_03;
    int * const * const * const * const * const x_05 = &x_04;
    int * const * const * const * const * const * const x_06 = &x_05;

    int * const * const * const * const * const * const * const
        x_07 = &x_06;

    int * const * const * const * const * const * const * const * const
        x_08 = &x_07;

    int * const * const * const * const * const * const * const * const
        * const x_09 = &x_08;

    int * const * const * const * const * const * const * const * const
        * const * const x_10 = &x_09;

    int * const * const * const * const * const * const * const * const
        * const * const * const x_11 = &x_10;

    int * const * const * const * const * const * const * const * const
        * const * const * const * const x_12 = &x_11;

    assert( *** *** *** ***x_12 == 0 );

    *** *** *** ***x_12 = 1;

    assert( *** *** *** ***x_12 == 1 );

    return 0;
}

