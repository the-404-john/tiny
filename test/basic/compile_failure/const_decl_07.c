struct Tmp {
    const int x;
};

int main() {
    struct Tmp arr[ 2 ] = {
        { .x = 1 },
        { .x = 2 }
    };

    arr[ 1 ].x = 0; // Error

    return 0;
}
