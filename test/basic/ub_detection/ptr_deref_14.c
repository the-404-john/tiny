struct Tmp {
    int x;
    int y;
};

int main() {
    struct Tmp arr[ 1 ] = {};
    struct Tmp *x = arr + 1;

    *x = ( struct Tmp ){ .x = 0, .y = 1 };

    return 0;
}
