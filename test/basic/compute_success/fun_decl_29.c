void foo() {

}

void bar( int x ) {
    if ( x == 0 )
        return;

    int y = 10;
    return;
}

int main() {
    foo();

    bar( 0 );
    bar( 1 );

    return 0;
}
