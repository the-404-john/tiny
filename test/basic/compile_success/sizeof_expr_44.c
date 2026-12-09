enum Tmp : int;

int foo() {
    enum Tmp : long long int {
        X,
        Y,
        Z
    };

    sizeof( enum Tmp );

    return 3;
}

int main() {
    enum Tmp : unsigned {
        X,
        Y,
        Z
    };

    sizeof( enum Tmp );

    return 0;
}
