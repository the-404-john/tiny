int main() {
    int *x = NULL;

    if ( false )
        x = NULL;
    else
        x = ( int[] ){ 0 };

    *x = 1;

    return 0;
}
