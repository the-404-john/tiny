int foo( int x ) {
    return 3;
}

int main() {
    foo( foo( 0 ) );

    return 0;
}

