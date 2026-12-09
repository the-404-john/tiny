int main() {
    int x;

    int y = *( true ? &x : nullptr );

    return 0;
}
