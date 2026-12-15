struct Tmp {
    int x;
};

int main() {
    const struct Tmp u = { .x = 42 };
    struct Tmp w = { .x = 1  };

    const struct Tmp x = w;

    assert( w.x == 1 );
    assert( x.x == 1 );

    int y = x.x;

    assert( w.x == 1 );
    assert( x.x == 1 );
    assert( y   == 1 );

    const int z = y;

    assert( w.x == 1 );
    assert( x.x == 1 );
    assert( y   == 1 );
    assert( z   == 1 );

    y = 0;

    assert( w.x == 1 );
    assert( x.x == 1 );
    assert( y   == 0 );
    assert( z   == 1 );

    assert( u.x == 42 );

    w = u;

    assert( w.x == 42 );
    assert( x.x == 1  );
    assert( y   == 0  );
    assert( z   == 1  );

    return 0;
}
