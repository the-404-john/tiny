int main() {
    do
        ( void )( struct Tmp { int x; } ){ 0 };
    while ( false );

    struct Tmp x = { .x = 0 }; // Error

    return 0;
}
