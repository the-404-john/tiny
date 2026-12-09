int foo( int *x ) {
    x += 2;

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( arr );

    return 0;
}
