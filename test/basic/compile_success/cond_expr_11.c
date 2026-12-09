int main() {
    int x = 0;
    const int *y = &x;

    int tmp = *( true ? &x : y );

    return 0;
}
