int main() {
    struct Tmp {
        int x[]; // Error
        int y;
    };

    return 0;
}
