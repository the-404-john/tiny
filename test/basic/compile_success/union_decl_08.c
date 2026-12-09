int main() {
    union { int x; float y; } x = { .x = 0 };

    return 0;
}
