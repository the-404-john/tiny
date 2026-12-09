int main() {
    int x = 0;
    int y = 1;

    switch ( x ) {
        case 0:
            switch ( y ) {
                case 0:
                    int a = 0;
                    break;

                case 1:
                    int b = 1;
                    break;

                default:
                    int c = 2;
                    break;
            }

            break;

        case 1:
            switch ( y ) {
                case 0:
                    int a = 0;
                    break;

                case 1:
                    int b = 1;
                    break;

                default:
                    int c = 2;
                    break;
            }

            break;

        default:
            switch ( y ) {
                case 0:
                    int a = 0;
                    break;

                case 1:
                    int b = 1;
                    break;

                default:
                    int c = 2;
                    break;
            }

            break;
    }

    return 0;
}
