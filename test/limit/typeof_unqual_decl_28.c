int main() {
    int *ptr = nullptr;

    typeof_unqual( *ptr ) x; // Error

    return 0;
}
