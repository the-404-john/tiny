int main() {
    int x = 0;
    volatile int *z = &x;

    *( true ? &x : z ) = 1;

    return 0;
}
