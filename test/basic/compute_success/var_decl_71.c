int main() {
    long double x_01 = 3.36210314311209350626e-4932l;
    long double y_01 = 3.64519953188247460253e-4951l;

    long double x_02 = 0x1p-16382l;
    long double y_02 = 0x1p-16445l;

    assert( x_01 == x_02 );
    assert( y_01 == y_02 );

    long double x_03 = 1.18973149535723176502e+4932l;
    long double x_04 = 0x1.fffffffffffffffep+16383l;

    assert( x_03 == x_04 );

    return 0;
}
