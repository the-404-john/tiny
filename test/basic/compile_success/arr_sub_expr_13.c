int ( *foo() )[ 1 ] {
    static int arr[ 1 ][ 1 ];

    return arr;
}

int main() {
    foo()[ 0 ][ 0 ] = 1;

    return 0;
}
