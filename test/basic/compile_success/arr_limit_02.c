int ( *foo() )[ 1 ][ 1 ]      [ 1 ][ 1 ][ 1 ]
              [ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ]{
    static int arr[ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ]
                  [ 1 ][ 1 ][ 1 ] [ 1 ][ 1 ][ 1 ];

    return arr;
}

int main() {
    foo();

    return 0;
}
