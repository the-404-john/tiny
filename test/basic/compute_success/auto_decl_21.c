int main() {
    const auto x = 0;

    // _Generic strips type qualifiers.
    //
    // Like... I get it, but why?
    assert(
        _Generic( ( x ),
            typeof( int ): 1,
            default: 0
        )
    );

    return 0;
}
