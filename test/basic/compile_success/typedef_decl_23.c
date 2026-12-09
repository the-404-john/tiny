int foo( int x, float y ) {
    return 3;
}

int main() {
    typedef int ( *fun )( int, float );

    fun x = foo;

    return 0;
}
