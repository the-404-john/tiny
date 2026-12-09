int main() {
    static_assert( _Generic( 1, int: 1, default: 0 ) );

    return 0;
}
