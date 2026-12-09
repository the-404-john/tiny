typedef void ( *F1 )( void );
typedef F1   ( *F2 )( void );
typedef F2   ( *F3 )( void );
typedef F3   ( *F4 )( void );
typedef F4   ( *F5 )( void );

void ( *( *( *( *( *( *foo )( void ) )( void ) )( void ) )( void ) )( void ) )( void );

static int hits = 0;

void level_0( void ) {
    hits++;
}

F1 level_1( void ) {
    return level_0;
}

F2 level_2( void ) {
    return level_1;
}

F3 level_3( void ) {
    return level_2;
}

F4 level_4( void ) {
    return level_3;
}

F5 level_5( void ) {
    return level_4;
}

int main() {
    foo = level_5;

    F5 x_1 = foo(); assert( x_1 == level_4 );
    F4 x_2 = x_1(); assert( x_2 == level_3 );
    F3 x_3 = x_2(); assert( x_3 == level_2 );
    F2 x_4 = x_3(); assert( x_4 == level_1 );
    F1 x_5 = x_4(); assert( x_5 == level_0 );

    assert( hits == 0 );
    x_5();
    assert( hits == 1 );

    foo()()()()()();

    assert( hits == 2 );

    return 0;
}
