int *** *** *** *** foo( int *** *** *** *** x ) {
    return x;
}

int main() {
    int x = 0;
    int *x_01 = &x;
    int **x_02 = &x_01;
    int ***x_03 = &x_02;
    int * ***x_04 = &x_03;
    int ** ***x_05 = &x_04;
    int *** ***x_06 = &x_05;
    int *** *** *x_07 = &x_06;
    int *** *** **x_08 = &x_07;
    int *** *** *** x_09 = &x_08;
    int *** *** *** *x_10 = &x_09;
    int *** *** *** **x_11 = &x_10;
    int *** *** *** ***x_12 = &x_11;

    assert( x_12 == foo( x_12 ) );
    assert(    0 == *** *** *** ***foo( x_12 ) );

    *** *** *** ***foo( x_12 ) = 1;

    assert( x_12 == foo( x_12 ) );
    assert(    1 == *** *** *** ***foo( x_12 ) );

    return 0;
}

