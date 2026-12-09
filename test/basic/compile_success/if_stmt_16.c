int main() {
    int x = 0;

    if ( true ) {
        if ( false )
            x += 1;
        else
            x += 2;
    }
    else {
        x += 3;
    }

    return 0;
}
