int main() {
    int x;
    int *ptr = &x;

    assert( ptr == nullptr ); // Error

    return 0;
}
