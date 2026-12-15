void foo() {
}

int main() {
    for ( ; foo(); ) { // Error
        break;
    }

    return 0;
}
