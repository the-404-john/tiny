struct Tmp {
    int x;
    int y;
};

int main() {
    alignof( struct Tmp ); // Error

    return 0;
}
