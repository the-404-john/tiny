int main() {
    int x = 0;

    assert( x == 0 );

    {
        unsigned x = 1;

        assert( x == 1 );

        {
            float x = 2;
        }

        assert( x == 1 );

        x = 3;

        assert( x == 3 );

        {
            char x = 4;
        }

        assert( x == 3 );

        x = 5;
    }

    assert( x == 0 );

    x = 6;

    return 0;
}
