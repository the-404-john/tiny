struct Tmp {
    unsigned x: 3;
    unsigned y: 5;
    unsigned z: 10;
};

int main() {
    alignof( struct Tmp );

    return 0;
}
