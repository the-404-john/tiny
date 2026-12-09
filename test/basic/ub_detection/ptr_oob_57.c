int foo( int arr[ 1 ] ) {
    arr -= 1;

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( arr );

    return 0;
}
