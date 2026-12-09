int main() {
    auto x = ( union { int x; float y; } ){ .x = 0 };

    return 0;
}
