#ifndef MAKE_AI_BETTER_H
#define MAKE_AI_BETTER_H

#ifdef __cplusplus
extern "C" {
#endif

/* All arguments must be NUL-terminated UTF-8 strings. Pass "" for no selections.
 * Use comma-separated IDs and language "en" or "zh-CN".
 * NULL signals invalid input, unknown entries or incompatible selections.
 * Release each returned string exactly once with mab_free. */
char *mab_join(const char *ids, const char *language);
char *mab_compose(const char *task, const char *aim, const char *object,
                  const char *mode, const char *ids, const char *language);
void mab_free(char *result);

#ifdef __cplusplus
}
#endif
#endif
