int main() {
    int *ptr;

    {
        int x;
        ptr = &x;
    }

    *ptr = 1; // Error

    return 0;
}
