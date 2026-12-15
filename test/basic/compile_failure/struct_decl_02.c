int main() {
    struct Tmp {
        struct Tmp x; // Error
    };

    return 0;
}
