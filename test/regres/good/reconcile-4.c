bool fn()
{
    return true;
}

int reconcile_logical( bool b )
{
    /* The original problem was:
     *
     * 1. left operand evaluates into rv
     * 2. rv is assigned to tmp0
     * 3. && snapshots and wants to evaluate to t1
     * 4. second fn() evaluates into rv
     * 5. reconcile, rv (with rhs result) is protected
     * 6. tmp0 cannot be put back to rv
     */
    return fn() + ( b && fn() );
}

int main()
{
    assert( reconcile_logical( true ) == 2 );
    assert( reconcile_logical( false ) == 1 );
    return 0;
}

