struct Tmp {
    int x;

    struct { // Error
        int y;
    } z;
};

int main() {
    return 0;
}
