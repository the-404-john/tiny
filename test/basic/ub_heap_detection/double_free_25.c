#include <assert.h>
#include <stdlib.h>

struct Node {
    int val;
    struct Node *next;
};

void free_node( struct Node *node ) {
    assert( node != nullptr );

    free( node->next );
    free( node );
}

int main() {
    struct Node *fst = ( struct Node * ) malloc( sizeof( struct Node ) );
    assert( fst != nullptr );

    struct Node *snd = ( struct Node * ) malloc( sizeof( struct Node ) );
    assert( snd != nullptr );

    fst->next = snd;
    snd->next = fst;

    free_node( snd );
    free_node( fst );

    return 0;
}
