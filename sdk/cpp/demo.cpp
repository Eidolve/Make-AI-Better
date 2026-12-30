#include "mab.hpp"
#include <iostream>

int main(int argc, char **argv) {
    const bool en = argc > 1 && std::string(argv[1]) == "--en";
    const auto task = en ? "Make editing a large image interactive." : "让我能在大图上实时调色。";
    std::cout << mab::compose(task, "build", "software", "direct",
                              "25,27,37,170,172", en ? "en" : "zh-CN") << '\n';
}
