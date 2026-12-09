int foo( int x ) {
    return 3;
}

int bar( int x ) {
    return 3;
}

int main() {
    int ( *arr[ 2 ] )( int ) = { foo, bar };

    arr[ 0 ]( 5 );

    return 0;
}
