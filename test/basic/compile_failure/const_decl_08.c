struct Tmp {
    int x;
};

int main() {
    const struct Tmp arr[ 2 ] = {
        { .x = 1 },
        { .x = 2 }
    };

    arr[ 0 ].x = 0; // Error

    return 0;
}
