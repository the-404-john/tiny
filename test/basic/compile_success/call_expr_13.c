int foo( int ) {
    return 3;
}

int bar( int ) {
    return 3;
}

int main() {
    int ( *arr[ 2 ] )( int x ) = { foo, bar };

    arr[ 0 ]( 5 );

    return 0;
}
