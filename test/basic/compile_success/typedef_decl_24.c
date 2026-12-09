int foo( int, float ) {
    return 3;
}

int main() {
    typedef int ( *fun )( int x, float y );

    fun x = foo;

    return 0;
}
