int main() {
    int x = 0;

    _Generic(( x ), // Error
        int: 1,
        long: 2,
        long long: 3
    );

    return 0;
}
