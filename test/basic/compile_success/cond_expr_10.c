int main() {
    int *x = nullptr;
    const int *y = nullptr;

    ( true ? x : y );

    return 0;
}
