int main() {
    struct Tmp {
        int x;
        int y;
    };

    auto x = ( struct Tmp ){ .x = 0, .y = 1 }; // Error

    return 0;
}
