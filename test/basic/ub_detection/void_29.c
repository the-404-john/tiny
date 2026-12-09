void foo( void ) {
}

int main() {
    void ( *fun )( void ) = foo;
    void *x = ( void * ) fun;

    return 0;
}
