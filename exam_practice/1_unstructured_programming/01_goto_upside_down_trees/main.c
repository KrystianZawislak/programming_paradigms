#include <stdio.h>

int main(void){
    int height, row, i;
    char c;

begin:
    if (scanf("%d", &height) != 1) goto end;
    if (height < 1) goto begin;
    c = '@';
    if (height % 3) c = '+';
    row = height;

draw_row:
    printf("%*s", height - row, "");
    i = 0;

draw_char:
    putchar(c);
    i++;
    if (i < 2 * row - 1) goto draw_char;
    putchar('\n');
    row--;
    if (row > 0) goto draw_row;
    if (height != 5) goto begin;

end:
    return 0;
}
