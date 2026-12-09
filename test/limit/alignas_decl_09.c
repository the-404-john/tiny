struct Tmp {
    alignas( 16 ) int x; // Error
    int y;
};

int main() {
    return 0;
}
