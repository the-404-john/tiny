int foo( int *x ) {
    x++;

    return 3;
}

int main() {
    int arr[ 1 ];

    foo( arr + 1 );

    return 0;
}
