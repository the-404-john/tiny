struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp arr[ 4 ] = {
        [ 0 ] = { 1, 10 },
        [ 1 ] = { 2, 20 },
        [ 2 ] = { 3, 30 },
        [ 3 ] = { 4, 40 }
    };

    return 0;
}
