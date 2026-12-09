int int_abs( int x ) {
    if ( x < 0 )
        return -x;
    else
        return x;
}

long long_abs( long x ) {
    if ( x < 0 )
        return -x;
    else
        return x;
}

long long long_long_abs( long long x ) {
    if ( x < 0 )
        return -x;
    else
        return x;
}

int main() {
    int x = 0;

    _Generic(x, // Error
        int: int_abs,
        long: long_abs,
        long long: long_long_abs
    )(x);

    return 0;
}
