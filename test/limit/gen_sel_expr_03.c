int main() {
    _Generic(0, // Error
        int: 1,
        default: 2
    );

    return 0;
}
