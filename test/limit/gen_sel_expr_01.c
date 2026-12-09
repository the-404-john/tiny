int main() {
    _Generic(0, // Error
        int: 1,
        long: 2,
        long long: 3
    );

    return 0;
}
