int foo( int x, int arr[ x ] ) {
    arr -= 1;

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( 10, arr );

    return 0;
}
