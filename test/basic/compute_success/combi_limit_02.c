void ( *( *( *( *( *( *foo )( void ) )( void ) )( void ) )( void ) )( void ) )( void );

void bar(void) {
}

void ( *level_5( void ) )( void ) {
    return bar;
}

void ( *( *level_4( void ) )( void ) )( void ) {
    return level_5;
}

void ( *( *( *level_3( void ) )( void ) )( void ) )( void ) {
    return level_4;
}

void ( *( *( *( *level_2( void ) )( void ) )( void ) )( void ) )( void ) {
    return level_3;
}

void ( *( *( *( *( *level_1( void ) )( void ) )( void ) )( void ) )( void ) )( void ) {
    return level_2;
}

int main() {
    foo = level_1;

    foo()()()()()();

    return 0;
}

