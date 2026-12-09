int main() {
    auto x = 1llu;

    assert( x == 1llu );
    assert(
        _Generic( ( x ),
            typeof( long long unsigned ): 1,
            default: 0
        )
    );

    return 0;
}
