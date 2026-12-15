int main() {
    for ( int i = 0; i < 10; ++i ) {
        struct Tmp {
            int x;
            int y;
        };
    }

    struct Tmp x = { .x = 0, .y = 1 }; // Error

    return 0;
}
