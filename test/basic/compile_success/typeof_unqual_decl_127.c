int foo( int x, int y ) {
    return 3;
}

int main() {
    typeof_unqual( foo( 0, 1 ) ) x;

    return 0;
}
