struct Tmp {
    int arr[ 2 ];
};

struct Tmp foo() {
    return ( struct Tmp ){ { 1, 2 } };
}

int main() {
    int *ptr;

    for ( ptr = foo().arr; ; ) {
        return *ptr - 1;
    }
}
