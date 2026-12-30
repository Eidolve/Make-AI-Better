#include "mab.h"
#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    int en = argc > 1 && strcmp(argv[1], "--en") == 0;
    const char *task = en ? "Make editing a large image interactive." : "让我能在大图上实时调色。";
    char *result = mab_compose(task, "build", "software", "direct",
                               "25,27,37,170,172", en ? "en" : "zh-CN");
    if (!result) return 1;
    puts(result);
    mab_free(result);
    return 0;
}
