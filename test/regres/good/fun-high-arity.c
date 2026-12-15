int many( int a1, int a2, int a3, int a4,  int a5,  int a6,
          int a7, int a8, int a9, int a10, int a11, int a12 )
{
    return a12 * a1 * a11 * a2 * a10;
}
int main()
{
    int saveme = 42;
    int x = many( 2, 3, 0, 0, 0, 0, 0, 0, 0, 5, 7, 11 );
    assert( x == 2310 );
    assert( saveme == 42 );

    return 0;
}
