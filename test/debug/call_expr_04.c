int add( int fst, int snd ) {
    return fst + snd;
}

int main() {
    int x = add( add( 0, 1 ), add( 0, 1 ) );
    return 0;
}
