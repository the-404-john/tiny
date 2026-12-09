int foo( int x ) {
    typedef int X[ x ];

    X y = {};

    return 3;
}

int main() {
    foo( 3 );

    return 0;
}
