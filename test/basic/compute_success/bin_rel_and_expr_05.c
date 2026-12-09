int main() {
    int *ptr = nullptr;

    assert( !( ptr != nullptr && *ptr == 1 ) );

    return 0;
}
