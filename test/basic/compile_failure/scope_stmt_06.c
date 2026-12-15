int main() {
    if ( false )
        return 1;
    else
        ( void )( struct Tmp { int x; } ){ 0 };

    struct Tmp x = { .x = 0 }; // Error

    return 0;
}
