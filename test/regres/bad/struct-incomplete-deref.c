struct incomplete;

void foo( struct incomplete *inc )
{
    *inc;
}

int main()
{
    return 0;
}
