int main() {
    if ( true )
        ( void )( struct Tmp { int x; } ){ 0 };

    struct Tmp x = { .x = 0 }; // Error

    return 0;
}
