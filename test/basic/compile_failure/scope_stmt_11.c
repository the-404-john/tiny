int main() {
    int y = 0;

    do
        ++y;
    while ( ( struct Tmp { int x; } ){ 0 }.x != 0 );

    struct Tmp x = { .x = 0 }; // Error

    return 0;
}
