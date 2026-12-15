void foo() {
}

int main() {
    while ( foo() ) { // Error
        break;
    }

    return 0;
}
