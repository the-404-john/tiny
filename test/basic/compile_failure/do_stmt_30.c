int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { .x = 0, .y = 1 };

    do {
        continue;
    } while ( x ); // Error

    return 0;
}
