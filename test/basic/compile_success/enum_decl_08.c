enum Tmp : int;

int foo() {
    enum Tmp : int {
        X = 2,
        Y,
        Z
    };

    return 3;
}

int main() {
    enum Tmp : int {
        X = 1,
        Y,
        Z
    };

    enum Tmp x = X;

    return 0;
}

