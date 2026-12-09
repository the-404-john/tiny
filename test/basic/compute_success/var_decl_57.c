int main() {
    signed long int x = 9'223'372'036'854'775'807l;
    signed long int y = -9'223'372'036'854'775'807l - 1l;

    assert( x == 9'223'372'036'854'775'807l );
    assert( y == -9'223'372'036'854'775'807l - 1l );

    return 0;
}
