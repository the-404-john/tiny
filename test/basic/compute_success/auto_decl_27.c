int main() {
    constexpr auto x = 0;

    assert(
        _Generic( ( x ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
