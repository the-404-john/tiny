struct Tmp {
    int x;
    int y;
};

int main() {
    typeof( struct Tmp ) x; // Error
    return 0;
}
