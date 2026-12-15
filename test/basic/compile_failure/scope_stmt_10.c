int main() {
    while ( ( struct Tmp { int x; } ){ 0 }.x != 0 )
        return 1;

    struct Tmp x = { .x = 0 }; // Error

    return 0;
}
