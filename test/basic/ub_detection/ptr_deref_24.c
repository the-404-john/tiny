int foo( void * x ) {
    return *x;
}

int main() {
    int x = 0;

    foo( &x );

    return 0;
}
