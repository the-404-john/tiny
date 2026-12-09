int main() {
    union {
        int x;
        void *y;
    } x = { .y = nullptr };

    assert( x.y == nullptr );

    return 0;
}
