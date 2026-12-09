int ( *foo() )[ 1 ] {
    static int arr[ 1 ][ 1 ];

    return arr;
}

int main() {
    0[ foo() ][ 0 ] = 1;

    return 0;
}
