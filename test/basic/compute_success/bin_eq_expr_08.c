int main() {
    float pos_inf   = 1.0f / 0.0f;
    float neg_inf   = -1.0f / 0.0f;
    float nan_val   = 0.0f / 0.0f;
    float neg_zero  = -0.0f;
    float pos_zero  = 0.0f;

    assert( pos_zero == neg_zero );
    assert( neg_zero == pos_zero );

    assert( !( 1.0f == pos_inf ) );
    assert( !( -1.0f == pos_inf ) );
    assert( !( pos_inf == 1.0f ) );
    assert( !( pos_inf == -1.0f ) );

    assert( !( 1.0f == neg_inf ) );
    assert( !( -1.0f == neg_inf ) );
    assert( !( neg_inf == 1.0f ) );
    assert( !( neg_inf == -1.0f ) );

    assert( !( nan_val == 1.0f ) );
    assert( !( 1.0f == nan_val ) );
    assert( !( nan_val == pos_inf ) );

    assert( neg_zero == neg_zero );
    assert( pos_zero == pos_zero );
    assert( pos_inf == pos_inf );
    assert( neg_inf == neg_inf );

    assert( !( nan_val == nan_val ) );

    return 0;
}
