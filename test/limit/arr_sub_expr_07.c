struct Tmp {
    int arr[ 4 ];
};

int main() {
    struct Tmp x = {};

    0[ x.arr ] = 1; // Error

    return 0;
}
