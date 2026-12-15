int main() {
    struct Tmp {
        int x;
    };

    struct Tmp { // Error
        char x;
    };

    return 0;
}
