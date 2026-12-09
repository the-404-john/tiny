int main() {
    struct Tmp {
        int x;
        int y;
    };

    struct Tmp x = { .x = 0, .y = 1};

    if ( x ) {
        return 0; // Error
    }

    return 1;
}
