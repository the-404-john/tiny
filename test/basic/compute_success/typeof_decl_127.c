int foo( int x, int y ) {
    return 3;
}

int main() {
    typeof( foo( 0, 1 ) ) x;

    return 0;
}
