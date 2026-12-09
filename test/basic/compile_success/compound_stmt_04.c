int main() {
    int x = 0;

    {
        unsigned x = 1;

        {
            float x = 2;
        }

        x = 3;

        {
            char x = 4;
        }

        x = 5;
    }

    x = 6;

    return 0;
}
