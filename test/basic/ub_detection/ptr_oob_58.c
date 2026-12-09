int foo( int arr[ 10 ] ) {
    arr += 2;

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( arr );

    return 0;
}
