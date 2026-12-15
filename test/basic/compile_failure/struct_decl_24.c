int main() {
    struct Tmp {
        struct Tmp { // Error
            int x;
            int y;
        };
    };

    return 0;
}
