int main() {
    struct Tmp {
        unsigned x: 1024; // Error
    };

    return 0;
}
