int foo( int x ) {
    return 3;
}

int ( *get_fn( void ) )( int ) { // Error
    return foo;
}

int main() {
    return 0;
}
