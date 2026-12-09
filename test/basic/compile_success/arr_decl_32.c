struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp arr[ 4 ] = {
        [ 3 ] = { 4, 40 },
        [ 2 ] = { 3, 30 },
        [ 1 ] = { 2, 20 },
        [ 0 ] = { 1, 10 }
    };

    return 0;
}
