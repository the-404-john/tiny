int main() {
    int x;
    int *ptr = nullptr;

    true ? &x : ptr + 1;

    return 0;
}
