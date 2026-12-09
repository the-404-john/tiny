int ( *foo() )[ 1 ] {
    static int arr[ 1 ][ 1 ] = {};

    return arr;
}

int main() {
    int x = 0[ foo() ][ 0 ];

    return 0;
}
