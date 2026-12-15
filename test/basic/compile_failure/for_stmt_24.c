int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { .x = 0, .y = 1 };

    for ( ; x; ) { // Error
        break;
    }

    return 0;
}
