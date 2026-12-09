enum Tmp {
    X
};

int main() {
    alignof( enum Tmp ); // Error

    return 0;
}
