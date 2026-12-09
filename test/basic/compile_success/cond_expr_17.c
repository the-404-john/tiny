int main() {
    int x;
    int *ptr = nullptr;

    true ? &x : -1 + ptr;

    return 0;
}
