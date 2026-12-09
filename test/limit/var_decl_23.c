int foo( int x ) {
    return 3;
}

int bar( int x ) {
    return 3;
}

int main() {
    int ( *arr[ 2 ] )( int x ) = { foo, bar }; // Error

    return 0;
}
