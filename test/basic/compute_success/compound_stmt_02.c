int main() {
    int x = 0;

    assert( x == 0 );

    {
        unsigned x = 1;

        {
            long int x = -1;
            assert( x == -1 );
        }

        assert( x == 1 );
    }

    assert( x == 0 );

    return 0;
}
