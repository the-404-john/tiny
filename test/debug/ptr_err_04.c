int main() {
    int x;
    int * const ptr = nullptr;

    ptr = &x; // Error

    return 0;
}
