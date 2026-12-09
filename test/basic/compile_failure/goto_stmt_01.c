void foo( int x ) {
    goto out;

    int y[ x ];

out:
    return;
}

int main() {
    foo( 3 );
    return 0;
}
