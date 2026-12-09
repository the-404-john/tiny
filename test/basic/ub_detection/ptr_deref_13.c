struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp arr[ 1 ] = {};
    struct Tmp *x = arr + 1;

    struct Tmp y = *x;

    return 0;
}
