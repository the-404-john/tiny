int main() {
    enum Tmp { X };

    struct Tmp { // Error
        int x;
    };

    return 0;
}
